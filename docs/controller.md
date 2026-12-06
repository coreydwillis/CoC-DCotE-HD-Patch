# Controllers

> Play with an Xbox or PlayStation controller, with the Xbox version's layout.

The PC version only knows keyboard and mouse. The launcher's fixes turn a controller into the keys and mouse buttons
of your key bindings, so a change to your bindings applies to the pad too. Mouse and keyboard keep working at the same
time, and you can plug the pad in or out at any time.

## Supported controllers

| Controller | How it is read |
|---|---|
| Xbox One, Xbox Series and other XInput pads | XInput |
| DualShock 4 (PS4) | Directly, over USB or Bluetooth |
| DualSense and DualSense Edge (PS5) | Directly, over USB or Bluetooth |

PlayStation controllers need no Steam Input or DS4Windows. If an XInput pad is connected, it is used first.

## Layout

The default layout follows the Xbox version's manual (**Controller Configuration 1**).

| Button | Action | Button | Action |
|---|---|---|---|
| Left stick | Move (speed follows the tilt) | LB / L1 | Quick heal |
| Right stick | Look | RB / R1 | Inventory |
| RT / R2 | Fire | Right stick click | Sneak |
| LT / L2 | Aim | View / Share | Skip scene |
| A / Cross | Action | Start / Options | Menu |
| B / Circle | Crouch | D-pad up | Next weapon |
| X / Square | Jump | D-pad down | Show or hide weapon |
| Y / Triangle | Reload | D-pad left and right | Lean left or right |

The Xbox version leaned with the stick in sneak mode. The PC version has its own lean keys, so the d-pad leans.

In menus, the d-pad selects entries like the arrow keys, the stick moves the pointer, A confirms and Start goes back.
B only ever crouches.

## Analog walking

Like on the Xbox, the walking speed follows how far you tilt the stick: a light tilt sneaks, a full tilt walks at
normal speed. Measured in the game, 100, 58 and 40 percent tilt give 100, 56 and 37 percent speed.

You walk in any direction, not only eight. Within 15 degrees of straight ahead you walk exactly straight, so the stick
doesn't have to be held perfectly.

## Settings

The launcher's **Controller** page turns support on or off, and sets the camera speed and vertical inversion. See
[Using the launcher](launcher.md#controller).

## Related

- [Using the launcher](launcher.md#use-the-launcher-with-a-controller): control the launcher itself with a pad.
- [Technical notes](technical-notes.md#controller): how the pad is mapped onto the game.
