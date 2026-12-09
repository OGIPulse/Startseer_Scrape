# ROGII | Help Resources

Source: https://kb.solo.cloud/Limitations

[StarSteer](/StarSteer)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Limitations

# Undo Button Limitations (StarSteer version 26.1)

If the Undo button is grayed out or only lets you go back one step during live streaming, this happens for the following reason:  
  
When you stream live data or work in a Solo cloud project, StarSteer constantly syncs in the background to keep your project up to date and in step with other team members. Every time a background update or cloud sync happens, StarSteer resets your action history to prevent data conflicts. Because of these frequent updates, you will typically only be able to undo the most recent action you took since the last sync.

## Events that clear the undo button history

The Undo stack is cleared whenever any of the following triggers occur:

* A project is opened
* The positions of the horizons in the active interpretation are changed
* The Azimuth VS is changed
* Geosteering mode is exited
* The active interpretation is changed
* Changing the taper type for any horizon
* Shortening/lengthening at the beginning and end of the trajectory
* Creating an EM in the interpretation (starting with 2021.2, Undo/Redo is supported when changing the number of segments if an EM is present
* Starting with version 2025.2: applying the Set Interpretation Start tool
* Solo project: incoming notification about a change to the active interpretation or trajectory
* Close Project
* Disconnect