# Toolkit decision and references

- Existing GUI stack present? Reuse it unless there is a documented blocker.
- Native C++ binary a hard requirement? Do not choose a Python wrapper. Consider Qt Widgets for traditional complex desktop interfaces, FLTK for modest interfaces, or Dear ImGui for internal debug/editor tools. Check upstream licensing and distribution obligations for the exact versions/modules before choosing. ImGui is not a universal accessibility/RTL solution.
- Local wrapper allowed, Python and Tk already available? Tk can be a low-dependency choice for a small form. UI rendering and shaping still vary by platform; byte-correct Arabic output is not proof of visual Arabic shaping.
- No compatible toolkit/display? Implement and test the adapter only when useful and report limitations. Ask for a supported target before claiming the GUI is ready.
- Never use unattended package installs or a paid service merely to make a demo pass.

Primary references (reference only; no copied source):
- Qt Widgets: https://doc.qt.io/qt-6/widgets-getting-started.html
- Qt CMake: https://doc.qt.io/qt-6/cmake-get-started.html
- Qt process: https://doc.qt.io/qt-6/qprocess.html
- Dear ImGui: https://github.com/ocornut/imgui
- FLTK: https://github.com/fltk/fltk
- Python subprocess: https://docs.python.org/3/library/subprocess.html
- Tkinter: https://docs.python.org/3/library/tkinter.html

Research comparison: https://github.com/makcodeir/dear-imgui-skill and https://github.com/muhosekerci/imgui-ui-ux-engineering cover Dear ImGui-specific UI. This skill's intended focus is the safe, framework-neutral existing CLI integration contract and evidence. No exclusive-market claim is made.
