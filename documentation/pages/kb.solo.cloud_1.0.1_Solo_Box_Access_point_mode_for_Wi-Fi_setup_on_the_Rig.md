# ROGII | Help Resources

Source: https://kb.solo.cloud/1.0.1+Solo+Box+Access+point+mode+for+Wi-Fi+setup+on+the+Rig

[Solo Box and WITSML Server /](/Solo+Box+and+WITSML+Server) [1.0 Initial Setup on the Rig](/1.0+Initial+Setup+on+the+Rig)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

1.0.1 Solo Box Access point mode for Wi-Fi setup on the Rig

To set up a Wi-Fi connection on the Rig using a laptop;

1. First, power on the Solo Box.
2. Within one minute, the "SOLOBOX-AP" access point should appear.
3. Users can connect to these access point with password SBRogiiCOM
4. Once the connection is established, open Windows PowerShell and connect to the Solo Box via SSH by entering the command

   ```
   ssh rogii@solobox.local
   ```

   When prompted, enter the Solo Box password.

![image-20240722-161030.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4622843915/image-20240722-161030.png?version=1&modificationDate=1721664635273&cacheVersion=1&api=v2&width=537&height=277)![image-20241025-154842.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4622843915/image-20241025-154842.png?version=1&modificationDate=1729871324473&cacheVersion=1&api=v2&width=757&height=215)

Once the connection is established,   
  
type in;

```
sudo -i
```

then:

```
nmtui
```

select the desired Wi-Fi access point and enter its password when prompted.

Once the connection is successful, there’ll be an \* next to the connection.

![image-20240722-161909.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4622843915/image-20240722-161909.png?version=1&modificationDate=1721665154851&cacheVersion=1&api=v2&width=760&height=410)![image-20240722-162123.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4622843915/image-20240722-162123.png?version=1&modificationDate=1721665287717&cacheVersion=1&api=v2&width=760&height=410)![image-20240722-162240.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4622843915/image-20240722-162240.png?version=1&modificationDate=1721665364540&cacheVersion=1&api=v2&width=760&height=410)

Then, verify the internet connection by running:

```
ping 1.1.1.1
```

If you receive a response, the connection is successful.

![image-20240722-162404.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/4622843915/image-20240722-162404.png?version=1&modificationDate=1721665449784&cacheVersion=1&api=v2&width=760&height=410)