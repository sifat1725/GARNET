"""Exercise first-use downloader setup in a signed Android release on an emulator."""

import re
import subprocess
import sys
import time
from contextlib import contextmanager
from xml.etree import ElementTree


PACKAGE = 'app.garnet.garnet'
UI_DUMP = '/sdcard/garnet-inspect.xml'
OFFLINE_ERROR = 'YouTube did not provide the requested audio.'


def adb(*args, check=True):
    result = subprocess.run(
        [sys.argv[1], *args], capture_output=True, encoding='utf-8', timeout=25,
        check=check,
    )
    return result.stdout.strip()


def screen():
    output = adb('shell', 'uiautomator', 'dump', UI_DUMP, check=False)
    # UI Automator can return success while leaving the previous XML untouched.
    if f'dumped to: {UI_DUMP}' not in output:
        return []
    return list(ElementTree.fromstring(adb('shell', 'cat', UI_DUMP)).iter('node'))


def tap(node):
    left, top, right, bottom = map(int, re.findall(r'\d+', node.attrib['bounds']))
    adb('shell', 'input', 'tap', str((left + right) // 2), str((top + bottom) // 2))


def label(node):
    return ' '.join((node.get('content-desc') or node.get('text', '')).split())


def button(nodes, title):
    return next((node for node in nodes if node.get('enabled') == 'true' and
                 label(node).startswith(title)), None)


def visible_labels(nodes):
    return '\n'.join(filter(None, map(label, nodes)))


def wait_for_node(find, description):
    deadline = time.monotonic() + 25
    nodes = []
    while time.monotonic() < deadline:
        nodes = screen() or nodes
        node = find(nodes)
        if node is not None:
            return node
    raise AssertionError(f'{description} is missing. Last screen:\n{visible_labels(nodes)}')


@contextmanager
def offline_emulator():
    airplane, wifi, mobile_data = (
        adb('shell', 'settings', 'get', 'global', name)
        for name in ('airplane_mode_on', 'wifi_on', 'mobile_data')
    )
    try:
        adb('shell', 'cmd', 'connectivity', 'airplane-mode', 'enable')
        adb('shell', 'svc', 'wifi', 'disable')
        adb('shell', 'svc', 'data', 'disable')
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            connectivity = adb('shell', 'dumpsys', 'connectivity')
            if re.search(r'^Active default network:\s*none\s*$', connectivity, re.MULTILINE):
                print('Emulator has no active default network.', flush=True)
                break
            time.sleep(.5)
        else:
            raise AssertionError('The emulator still has an active default network.')
        yield
    finally:
        if airplane != '1':
            adb('shell', 'cmd', 'connectivity', 'airplane-mode', 'disable')
        adb('shell', 'svc', 'wifi', 'enable' if wifi == '1' else 'disable')
        adb('shell', 'svc', 'data', 'enable' if mobile_data == '1' else 'disable')


def test_inspect():
    tap(wait_for_node(lambda nodes: button(nodes, 'Downloader'), 'Downloader tab'))
    tap(wait_for_node(lambda nodes: next((node for node in nodes if
        node.get('class') == 'android.widget.EditText'), None), 'Downloader link field'))
    url = 'https://music.youtube.com/watch?v=GARNET_TEST'
    adb('shell', 'input', 'text', url)
    adb('shell', 'input', 'keyevent', 'KEYCODE_BACK')
    inspect = wait_for_node(lambda nodes: button(nodes, 'Inspect links') if any(
        node.get('text') == url for node in nodes) else None, 'Inspect button with the test URL')

    pid = adb('shell', 'pidof', PACKAGE)
    tap(inspect)
    print('Submitted a YouTube Music link for offline inspection.', flush=True)
    deadline = time.monotonic() + 100
    nodes = []
    while time.monotonic() < deadline:
        if adb('shell', 'pidof', PACKAGE, check=False) != pid:
            crash = adb('logcat', '-b', 'crash', '-d', '-v', 'threadtime')
            raise AssertionError('GARNET stopped while inspecting a link.\n' + crash)
        nodes = screen() or nodes
        # This message comes from yt-dlp, after the bundled Android runtime starts.
        if OFFLINE_ERROR in visible_labels(nodes) and button(nodes, 'Inspect links') is not None:
            print('Offline YouTube inspection returned a retryable error. GARNET is still running.')
            return
    raise AssertionError('Inspection never returned the expected offline error. Last screen:\n'
                         + visible_labels(nodes))


if __name__ == '__main__':
    if adb('shell', 'getprop', 'ro.kernel.qemu') != '1':
        raise SystemExit('Run this smoke test on an Android emulator with GARNET open to the library.')
    with offline_emulator():
        test_inspect()
