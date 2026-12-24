# C++ CLI to Desktop UI — ZoZoPeak Lab (experimental preview)

A reusable agent skill for wrapping an existing C++ CLI without changing its core. The demo is a harmless repeat-text tool with a Python/Tk native window. The runner is separate from the GUI. The GUI runs the approved fixture via structured argv and does not use a shell or network.

## Interface choice

The skill asks the user whether to preserve their current interface or preview compatible public ZoZoPeak designs. It never forces a new skin or treats web designs as native widget code. See `references/optional-design-catalog.md`.

## Layout

The `fixtures/`, `tests/` and `references/` folders are included in the repository, so clone it and run the commands from its root. `cpp-cli-to-desktop-ui-public.zip` is the earlier packaged snapshot.

## Start

Requires C++17 compiler (`g++`), Python 3.10+, Tkinter and a graphical display for the window.

```sh
g++ -std=c++17 -Wall -Wextra -Werror fixtures/text_tool.cpp -o text_tool
./text_tool --text 'مرحبا' --repeat 2
python3 fixtures/desktop.py --executable ./text_tool
```

Run automated checks:

```sh
python3 -B tests/test_fixture.py
```

Without `DISPLAY` on Linux, the actual widget test is skipped. On a graphical machine, the test creates the actual window and invokes its Run button with Arabic text and a failing input. The UI test does not visually verify RTL shaping or accessibility. Native-only apps should use the framework selection workflow, not this Python fixture.

## Boundaries

This fixture uses a trusted fixed executable, input constraints, and a 5-second timeout. For arbitrary third-party tools, confirm authorized execution and their side effects, output size, cancellation, working directory and encoding before using an adapter. No generic process control or arbitrary command entry is provided.

Gemini Neon reviewed the initial workflow; its recommendations informed the decision tree, CLI/GUI parity, isolated adapter, timeout and honest headless reporting. Code and tests were independently authored and executed in an isolated test environment. Existing skills and upstream libraries were studied as references, not copied.

## Status

Experimental preview. Nine automated checks passed; the graphical widget test was skipped because the test environment had no working display. Native GUI launch, rendering, keyboard navigation and visual RTL shaping remain unverified. Review the source and test it on the intended environment before installing or relying on it. MIT-licensed original skill and example; referenced upstream designs/libraries retain their own licenses.
