# ROGII | Help Resources

Source: https://kb.solo.cloud/Solo+Cloud+Integration

[TLog](/TLog)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Solo Cloud Integration

### Tlog connects to Solo Cloud, allowing users to push data automictically from their mudlogs into their StarSteer project via the cloud.

# **View Mode**

1. As a viewer, there is no need to connect to Solo. User can open local/desktop Tlog projects and view all data.

![image-20250825-180202.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20250825-180202.png?version=1&modificationDate=1756144918913&cacheVersion=1&api=v2&width=372&height=296)

# **Solo Sign-in**

When signed in to Solo, user will be able to create and make edits to Tlog projects. User will need to select project and the associated well.

![image-20250825-180243.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20250825-180243.png?version=1&modificationDate=1756144960475&cacheVersion=1&api=v2&width=372&height=296)

Once selecting “Solo Sign In”, User will be redirected to Solo browser login.

![image-20250825-180943.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20250825-180943.png?version=1&modificationDate=1756145381031&cacheVersion=1&api=v2&width=469&height=485)

After signing in, User can now select their project and respective well to begin working on the mudlog.

# **Multiple Solo accounts**

*New in TLog 2026.6.0.* You can stay signed in to more than one Solo account and switch between them without typing your credentials again. This helps if you work for several operators or keep a separate test account.

## **Add an account**

1. Click the button with your name on the right of the menu bar.
2. Select Add account. The Solo login page opens.

![image-20261116-161111.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20261116-161111.png?version=1&modificationDate=1794845475172&cacheVersion=1&api=v2&width=754&height=473)

3. Sign in with the other account. TLog adds it to your account list and makes it the active account.

## **Switch accounts**

1. Click the button with your name on the right of the menu bar.

![image-20261116-161339.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20261116-161339.png?version=1&modificationDate=1794845621501&cacheVersion=1&api=v2&width=754&height=473)

2. Select the account you want in the list. TLog signs you in with it right away.

When you switch, TLog shows the projects and wells of the new account. Save your work before switching.

![image-20261116-161420.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20261116-161420.png?version=1&modificationDate=1794845662646&cacheVersion=1&api=v2&width=754&height=473)

## **Remove an account**

Select **Remove** icon next to an account in the list, then confirm. **Sign Out** still works as before: it signs the current account out of Solo and removes it from the list.

![image-20261116-161631.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20261116-161631.png?version=1&modificationDate=1794845793301&cacheVersion=1&api=v2&width=512&height=184)

**Note:** TLog keeps each account signed in for a limited time. If a saved sign-in has expired, or the account's password was changed, TLog opens the Solo login page when you switch to it. Sign in again to continue.

# **Solo Connection Status**

New to TLog 2026.2.0 - allow users to see the real-time Solo connection status with integrated tooltips. To see the “Live Logging Server Status”, simply click on the button with your logged in name on the top right of the menu bar.  
  
Diagnostics:

* Allow user to roll back to the previous version
* Re-establish network connection if needed
* Revert to Server
* Pause any current live logging (for 1 hour) - to restart the live logging earlier, you need to close the application and start again.

![image-20260430-153533.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20260430-153533.png?version=1&modificationDate=1777563335048&cacheVersion=1&api=v2&width=354&height=414)

# **Automatic Push to Solo**

*New in TLog 2026.6.0.* When your project is linked to a Solo well, TLog sends your changes to Solo as you work. You no longer need to click **PUSH**. **Curves, % Lith, Interp Lith and lithology descriptions** reach StarSteer and other Solo products a few moments after you edit them.

You control what is sent on the **TLog → Solo** tab of the **Solo Streaming** window.

## **Open the TLog → Solo tab**

* Open a cloud well (**File → Open Cloud Well**).
* Click the **Solo Streaming** button on the right of the menu bar, or go to **File → Import → Solo Cloud**.
* Select the **TLog → Solo** tab.

![image-20261116-164826.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20261116-164826.png?version=1&modificationDate=1794847708579&cacheVersion=1&api=v2&width=760&height=591)

## **Choose what to send**

The left side lists the TLog items that can be sent: curves, % Lith tracks, Interp Lith tracks and lithology descriptions. Under “Tlog Data” column:

* Select the box next to each item you want to send.
* You can select only one % Lith track and one Interp Lith track.

![image-20261116-170844.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20261116-170844.png?version=1&modificationDate=1794848925953&cacheVersion=1&api=v2&width=267&height=336)

## **Choose where each item goes**

For each selected item, choose its target in Solo on the right side: under the “Mapping with Solo“ column

![image-20261116-171705.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20261116-171705.png?version=1&modificationDate=1794849427702&cacheVersion=1&api=v2&width=274&height=389)

| **Target** | **What happens** |
| --- | --- |
| Create new on the first push | TLog creates a new Solo object with a default name on the first push. |
| **+** (Create in Solo now) | TLog creates the Solo object now and sends the data straight away. A dialog asks for the name. The defaults are `<curve>_TLog`, "% Lith", "Interp Lith" and "Lithology Descriptions" |
| Solo objects | TLog sends the data into that existing object . A warning reminds you that the object's data will be replaced with TLog data |

TLog saves each target as soon as you pick it.

You can't send to a Solo object you are streaming *into* TLog on the **Solo → TLog** tab. This stops data from looping between the two. Curves that came from Solo default to **Create new**.

## **Append or Replace**

Choose how pushed data is written to Solo:

* **Append** adds new data to what is already in Solo. (Lithology and Descriptions are always written in full).
* **Replace** overwrites it.

![image-20261116-172323.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20261116-172323.png?version=1&modificationDate=1794849805652&cacheVersion=1&api=v2&width=760&height=275)

## **Start and stop the push**

* Click **Start Push** to turn on automatic push and **Stop Push** to turn it off.

![image-20261116-172557.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20261116-172557.png?version=1&modificationDate=1794849959611&cacheVersion=1&api=v2&width=760&height=66)

* Click **Push all now** to send every selected item at once, even when automatic push is off ( **Note: “Push all now“ always replace the data**)
* Each item shows the time of its **Last push** and its **Last error**, if any.
* You can change items and targets while the push is running. Changes apply from the next push.

The **Solo Streaming** button in the menu bar shows the state of both directions (Solo → TLog and TLog → Solo): off, active, pushing or error. Hover over it to see each direction, which computer is pushing, and the last error.

![image-20261116-173751.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5290295297/image-20261116-173751.png?version=1&modificationDate=1794850674499&cacheVersion=1&api=v2&width=242&height=102)

**Note:** only one computer pushes a well at a time. On other computers with the same well open, the button (Solo Streaming) shows that another client is pushing. The **Last push** and **Last error** columns stay empty there.