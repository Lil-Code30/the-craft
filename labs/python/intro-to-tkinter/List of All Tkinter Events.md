# Tkinter Events

Tkinter provides several events that allow you to respond to user interactions, such as mouse clicks, keyboard presses, mouse movements, and widget state changes.

## Common Tkinter Events

| Event               | Description                                                                                                                                                                                 |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `<Button-1>`        | The left mouse button was pressed. Button 2 is the middle button (where available), and button 3 is the right button.                                                                       |
| `<B1-Motion>`       | The mouse is moved while mouse button 1 is held down. Use `B2` for the middle button and `B3` for the right button.                                                                         |
| `<ButtonRelease-1>` | Mouse button 1 was released. This is often preferable to `<Button-1>` because the user can cancel an accidental click by moving the pointer outside the widget before releasing the button. |
| `<Double-Button-1>` | Mouse button 1 was double-clicked. You can also use `Double` or `Triple` as prefixes.                                                                                                       |
| `<Enter>`           | The mouse pointer entered the widget. This does not refer to pressing the Enter key.                                                                                                        |
| `<Leave>`           | The mouse pointer left the widget.                                                                                                                                                          |
| `<FocusIn>`         | Keyboard focus was moved to this widget or one of its children.                                                                                                                             |
| `<FocusOut>`        | Keyboard focus was moved from this widget to another widget.                                                                                                                                |
| `<Return>`          | The user pressed the Enter key.                                                                                                                                                             |
| `<Key>`             | The user pressed any key. The pressed character is available through the `char` attribute of the event object. Special keys return an empty string.                                         |
| `<KeyRelease>`      | The user released a keyboard key.                                                                                                                                                           |
| `<Motion>`          | The mouse pointer moved within the widget.                                                                                                                                                  |
| `<MouseWheel>`      | The user scrolled the mouse wheel up or down. Supported on Windows and macOS, but not directly on Linux.                                                                                    |
| `<Shift-Up>`        | The user pressed the Up arrow while holding the Shift key. You can also use modifiers such as `Alt`, `Shift`, and `Control`.                                                                |
| `<Configure>`       | The widget changed size or position. The new dimensions are available through the `width` and `height` attributes of the event object.                                                      |
| `<Activate>`        | The widget changed from an inactive state to an active state.                                                                                                                               |
| `<Deactivate>`      | The widget changed from an active state to an inactive state.                                                                                                                               |
| `<Destroy>`         | The widget is being destroyed.                                                                                                                                                              |
| `<Expose>`          | Part or all of the application or widget becomes visible after being covered by another window.                                                                                             |
| `<Map>`             | The widget is being made visible in the application. For example, when calling `.grid()`.                                                                                                   |
| `<Unmap>`           | The widget is being hidden and is no longer visible.                                                                                                                                        |
| `<Visibility>`      | At least part of the application window becomes visible on the screen.                                                                                                                      |

## Mouse Button Events

### Mouse Button Numbers

| Event        | Mouse Button        |
| ------------ | ------------------- |
| `<Button-1>` | Left mouse button   |
| `<Button-2>` | Middle mouse button |
| `<Button-3>` | Right mouse button  |

The following event names are equivalent:

- `<Button-1>`
- `<ButtonPress-1>`
- `<1>`

### Mouse Wheel Events

On Linux, mouse wheel events are handled using:

| Event        | Action      |
| ------------ | ----------- |
| `<Button-4>` | Scroll up   |
| `<Button-5>` | Scroll down |

On Windows and macOS, use `<MouseWheel>`.

## Keyboard Events

### Special Keyboard Keys

For a standard 102-key PC-style keyboard, Tkinter recognizes the following special key names:

| Key Name      | Keyboard Key  |
| ------------- | ------------- |
| `Cancel`      | Break         |
| `BackSpace`   | Backspace     |
| `Tab`         | Tab           |
| `Return`      | Enter         |
| `Shift_L`     | Shift         |
| `Control_L`   | Ctrl          |
| `Alt_L`       | Alt           |
| `Pause`       | Pause         |
| `Caps_Lock`   | Caps Lock     |
| `Escape`      | Esc           |
| `Prior`       | Page Up       |
| `Next`        | Page Down     |
| `End`         | End           |
| `Home`        | Home          |
| `Left`        | Left arrow    |
| `Up`          | Up arrow      |
| `Right`       | Right arrow   |
| `Down`        | Down arrow    |
| `Print`       | Print Screen  |
| `Insert`      | Insert        |
| `Delete`      | Delete        |
| `F1` – `F12`  | Function keys |
| `Num_Lock`    | Num Lock      |
| `Scroll_Lock` | Scroll Lock   |

### Binding Individual Characters

You can bind printable characters directly:

- `a` — User typed the letter `a`.
- `1` — User typed the number `1`.
- `<space>` — User pressed the Space bar.
- `<less>` — User pressed the less-than (`<`) key.

**Important:** `1` represents a keyboard binding, whereas `<1>` represents a mouse button binding.

## Source

- [Stack Overflow — List of all Tkinter events](https://stackoverflow.com/questions/32289175/list-of-all-tkinter-events)
