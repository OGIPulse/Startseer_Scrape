# ROGII | Help Resources

Source: https://kb.solo.cloud/Restricting+Floating+License

[Admin Panel](/Admin+Panel)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Restricting Floating License

This article explains how to restrict floating license access for specific users or user groups from the Admin Panel. Use these settings to control who can consume floating seats while keeping access rules clear for administrators and end users.

This setting is managed from the Admin Panel in [Admin Panel](/Admin+Panel). Managers can use it to reserve floating licenses for approved users or groups and prevent unintended seat consumption.

# Overview

Floating license restrictions let administrators decide who can use floating seats. The rule can be applied in two ways:

* **By user group** to manage access for a set of users at once
* **By individual user** to handle exceptions or direct restrictions

This is useful when an organization wants to:

* Reserve floating licenses for a limited audience
* Block access for users who should not consume shared seats
* Apply a broad group policy while keeping flexibility for individual cases

These restrictions affect floating license availability only. They do not replace role configuration, project permissions, or other Admin Panel access controls.

# Floating License Enforcement Rules

| Rule | How it works | Result |
| --- | --- | --- |
| Group-level restriction | A restriction is assigned to a user group. | All users in that group follow the group rule for floating license access. |
| Individual user restriction | A restriction is assigned directly to a user. | That user follows the individual rule regardless of broader group intent for that specific case. |
| No restriction configured | No user-level or group-level floating license restriction is applied. | The user follows the organization's default floating license access behavior. |

If a user is restricted individually, that individual restriction takes precedence for that user.

# Instructions

## Restrict floating licenses by user group

1. Open the the Admin panel (https://admin.solo.cloud).
2. Go to the area where user groups are managed.
3. Select the user group that should have controlled access to floating licenses.
4. Set the floating license access rule for that group to either allow or restrict access.
5. Save the change.

After the update is saved, members of that group follow the assigned floating license rule.

![uEqWvPD2hM (1).png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6752927769/uEqWvPD2hM%20(1).png?version=1&modificationDate=1793895350748&cacheVersion=1&api=v2&width=760&height=882)

## Restrict floating licenses for an individual user

1. Open the [Admin Panel](/Admin+Panel).
2. Go to the area where individual users are managed.
3. Select the user who needs a direct floating license restriction.
4. Set the floating license access rule for that user.
5. Save the change.

Use an individual user rule when one person needs a different license outcome than the rest of their group.

![XqVkOw63hd.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/6752927769/XqVkOw63hd.png?version=2&modificationDate=1793895375362&cacheVersion=1&api=v2&width=760&height=593)

Group rules are the fastest option for standard policy. Individual rules are best for exceptions.

# End-User Experience

## In Solo Feed

* If the user is allowed to consume a floating license, they can continue into the product as expected.
* If the user is restricted, they see that floating license access is unavailable to them.
* If a restriction badge is shown, it indicates that the user is blocked from using floating license access.

## In StarSteer

* If the user is allowed to consume a floating license, they can sign in and use the licensed experience normally.
* If the user is restricted, they receive a license unavailable message instead of consuming a floating seat.
* The result should be consistent with the rule configured in the Admin Panel.

For end users, the important outcome is simple: if they are restricted, they do not consume a floating license in Solo Feed or StarSteer.

# Restriction Badge Reference

| Badge or message | Meaning | Where it appears |
| --- | --- | --- |
| Restriction badge | The user is blocked from using floating license access. | User or group management views where restriction state is shown |
| License unavailable message | The user cannot consume a floating seat because access is restricted. | Solo Feed or StarSteer sign-in or access flow |

When should I use a group restriction instead of an individual restriction?

Use a group restriction when the same rule should apply to multiple users. Use an individual restriction when one user needs a direct exception.

What happens if I save a restriction for a single user?

That user follows the individual rule, and the restriction applies directly to them.

Will this change project permissions or user roles?

No. Floating license restrictions control access to floating seats only. They do not replace role or permission settings managed elsewhere in the Admin Panel.