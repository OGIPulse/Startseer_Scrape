# ROGII | Help Resources

Source: https://kb.solo.cloud/Single+Sign+On+SSO

[Admin Panel](/Admin+Panel)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Single Sign On (SSO)

## Prerequisites

To get started, you will need an Azure AD subscription. If you don't have a subscription, you can get a [free account](https://azure.microsoft.com/free/).

In this tutorial, you will configure and test Azure AD SSO in a test environment.

* SOLO Platform supports **OpenID Implicit flow** initiated SSO

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3193667697/OpenID%20Implicit%20Flow.png?version=1&modificationDate=1631032835432&cacheVersion=1&api=v2&width=442&height=223)

# SSO Configuration

---

## Configure and test Azure AD SSO for SOLO Platform

Configure and test Azure AD SSO with SOLO Platform using a test user called **Test User**. To configure and test Azure AD SSO with SOLO, complete the following steps:

1. Add SOLO Platform from the App registrations

   * Create an Azure AD test user in order to test Azure AD single sign-on with Test User
2. Configure SOLO Platform SSO

---

### Adding SOLO Platform from the App registrations

1. Sign in to the [Azure portal](https://portal.azure.com/) using a work account, school account, or personal Microsoft account.
2. Search for and select Azure Active Directory.
3. Within the Azure Active Directory overview menu, choose App Registrations -> New Registration.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3193667697/8.png?version=1&modificationDate=1631032655209&cacheVersion=1&api=v2&width=544&height=435)

4. Enter the name for the application., select the Single tenant application, and add the redirect URL:

<https://solo.cloud/sso/redirect> for the Web platform and click “Register”.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3193667697/scrnli_12_9_2020_12-06-36%20PM.png?version=1&modificationDate=1631032655241&cacheVersion=1&api=v2&width=544&height=440)

5. Application (client) ID and Directory (tenant) ID must be added to SOLO Platform Admin panel in the SSO tab.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3193667697/11.png?version=2&modificationDate=1631035248598&cacheVersion=1&api=v2&width=544&height=368)

6. Next, choose Authentication and tick the Access tokens and ID Tokens checkboxes.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3193667697/22.png?version=2&modificationDate=1631033868907&cacheVersion=1&api=v2&width=510&height=417)

---

## Applying Solo SSO Settings

1. Sign in to [SOLO](https://admin.solo.cloud) using a manager account.
2. Choose the SSO tab.
3. Select “Azure AD Settings“ and click “Edit”.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3193667697/33.png?version=1&modificationDate=1631032655253&cacheVersion=1&api=v2&width=442&height=456)

4. SSO Settings: Toggle the ‘Enabled’ switch to ON, then set Tenant ID and Client ID values from Azure AD.

The settings will be applied within 10 minutes.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3193667697/scrnli_11_30_2020_11-48-56%20AM.png?version=1&modificationDate=1631032655257&cacheVersion=1&api=v2&width=680&height=327)

---

# Configure SSO in Solo products

* Open any ROGII product to be taken to **sso.solo.cloud**.
* Enter email address.
* If SSO is enabled for your organization, you will be redirected to the company’s identity provider to sign in.
* Once signed in, you are returned to the original product.
* Users are remembered, so later sign-ins are faster and don’t require repeating the full process.

**Configure StarSteer- Legacy versions**

---

In StarSteer, open the Solo Server window, enter the Solo domain to the “Server“ field, tick the check box “Login with SSO“, and click “Connect“.

![](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/3193667697/scrnli_12_11_2020_5-54-49%20PM.png?version=1&modificationDate=1631032655261&cacheVersion=1&api=v2&width=272&height=221)

---

## Access Solo Cloud using SSO

---

To access all Solo Cloud web products using SSO, simply type in your browser:

*your\_organization.solo.cloud*

you will not need to type your password anymore!

Congratulations! You’re now connected to the Solo using SSO!