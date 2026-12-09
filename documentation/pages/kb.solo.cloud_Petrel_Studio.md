# ROGII | Help Resources

Source: https://kb.solo.cloud/Petrel+Studio

[Solo Feed /](/Solo+Feed) [Project Exchange](/Project+Exchange)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Petrel Studio

Project Exchange also lets you move data between **Solo** and **Petrel Studio**. It is a simple way to connect the two systems, browse available data, and run processes.

Petrel Studio supports **bi-directional transfer**. That means data can move from Solo to Petrel Studio and from Petrel Studio back to Solo, depending on the object type and process you choose.

![image-20261203-163222.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5611323393/image-20261203-163222.png?version=1&modificationDate=1796315545072&cacheVersion=1&api=v2&width=388&height=192)

# What this feature does

Feed Exchange connects Solo Feed to a Petrel Studio repository so users can:

* set up a connection from their local machine to Petrel Studio
* register that connection for use in Solo Feed by add a **Source** inside a Solo project
* browse Solo and Petrel Studio objects in the Exchange view
* create and run transfer processes
* move supported data types in either direction

Feed Exchange has expanded to support more object types and better usability, including multiple Petrel Studio connections, well matching, grouped tree views, and scheduled process execution.

# Key terms

A few terms appear often in the product and documentation:

* **Connection** — a named network link to Petrel Studio, typically defined by `host:port` in Solo Service Setup
* **Source** — the combination of your local machine and a configured Connection
* **Repository** — the Petrel Studio storage area that contains projects and technical data
* **Process** — a configured data transfer action that imports, exports, or syncs selected objects

If you are new to the feature, the easiest mental model is: **configure connection → register in Solo → add source → choose data → run process**.

# What you can exchange

Feed Exchange supports several data categories between Solo and Petrel Studio.

| Data type | What it includes | Typical use |
| --- | --- | --- |
| Well Headers & Trajectories | Well identity data, coordinates, KB values, trajectory surveys | Share base well structure between systems |
| Tops | Topsets and tops | Keep geological markers aligned |
| Logs | Log curves | Move subsurface measurements for interpretation |
| Well Plans | Planned trajectories | Compare planned and actual well paths |
| Grids | Grid surfaces | Share structural or mapping surfaces |
| Polygons & Interpretations | Interpretation objects and polygon-based content | Move mapped interpretation outputs |
| Well Attributes | Predefined and custom well attributes | Share descriptive well metadata |

# Before you start

To use Feed Exchange successfully, make sure the required software and licenses are in place.

* **Solo User license** with the Feed Exchange option enabled
* **PAPI license** if still required in your environment
* **Studio SDK license** on the Petrel Studio
* **Solo Service Setup** installed on the local machine
* Network access to the Petrel Studio host and port

A Petrel-related license is consumed when the connection is established and requested again during backend actions such as loading repository content or running processes. If the license is unavailable, transfers will not run.

# How to set it up - Solo Service

Use the steps below for a first-time setup.

[Download the latest Solo Service installer](https://software.rogii.com/soloservice/SoloService.zip)

1. Install **Solo Service Setup** on the machine that will connect to Petrel Studio.
2. Open the configurator and go to the **Exchange** tab.
3. Enter the required connection details:

   * **Connection** — set name for this connection. Use drop down to see existing ones or add new. Solo service allows up to maximum 10 connections.
   * **Host** — server name or address (Ip address, localhost…)
   * **Port** — the Petrel Studio service port
   * **Login** and **Password** — credentials for the connection
4. If your environment uses Windows authentication, enable **Use Windows Account Credentials** if available.
5. Click **Save** to validate the connection.
6. If all the information is correct, the connection will show success with green color.

![image-20260731-164636.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5611323393/image-20260731-164636.png?version=1&modificationDate=1785516398555&cacheVersion=1&api=v2&width=567&height=379)

A connection is saved only after successful validation. If validation fails, the system shows an error and does not save the connection.

After registration, the connection becomes available for use in Solo Feed. This registration is intended to be a one-time action and should persist through normal updates and database changes.

# How to use it in Solo Feed

Once connection setup is complete, go to the **Exchange** area in Solo Feed.

![image-20261203-164045.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5611323393/image-20261203-164045.png?version=1&modificationDate=1796316048403&cacheVersion=1&api=v2&width=760&height=383)

1. Open your Solo project.
2. Go to the **Project** **Exchange** and **Connect to Database**
3. Click **Petrel Studio**
4. Select the Source that matches your machine and configured connection.
5. Browse available Solo projects and Petrel Studio repositories.
6. Select the data or objects you want to transfer.
7. Run the process and monitor the result.

![image-20261203-164429.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5611323393/image-20261203-164429.png?version=1&modificationDate=1796316272261&cacheVersion=1&api=v2&width=760&height=329)

For the new version, users may also be able to:

a. search the wells and objects

b. filter for objects in the object trees

c. sorting

d. switch between grouped objects and object tree view across Solo and Petrel Studio

![image-20260801-193423.png](https://rogii-portal-prod.s3.amazonaws.com/static/kb/attachments/en/5611323393/image-20260801-193423.png?version=1&modificationDate=1785612867387&cacheVersion=1&api=v2&width=743&height=35)

# How matching and processing work

Feed Exchange includes logic to make transfers safer and easier to manage.

* **Well matching** helps identify the same well across systems using values such as Name, API/UWI, or Solo UUID
* **Processing modes** may let users control how data conflicts are handled, such as append or replace behavior
* **Validation on connect** prevents invalid connection definitions from being saved
* **Duplicate connection prevention** helps avoid saving the same host and port more than once in multi-connection setups

If data does not appear where expected, first confirm the correct Source is selected and that the well or object matching logic identifies the right target.

# Common issues and what to check

| Issue | Likely cause | What to check |
| --- | --- | --- |
| Connection cannot be saved | Validation failed | Verify host, port, credentials, and service availability |
| No sources available in Exchange | Connection not configured or Solo registration not completed | Check Solo Service Setup and confirm browser-based registration finished |
| Transfer does not run | License unavailable or process configuration incomplete | Confirm required licenses and review selected source and process settings |
| Objects are duplicated or mismatched | Well matching did not resolve to the intended object | Review identifiers such as Name, API/UWI, and UUID |
| Source cannot be removed | Running or locked processes exist | Wait for processes to finish or involve a Manager if required |

# User permissions and source removal

A Source can be removed from a project without deleting it company-wide.

* Users with **Interpreter**, **Power Interpreter**, or **Manager** roles can remove a source from a project
* If there are locked or running processes, only a **Manager** can remove the source
* When a source is removed, active processes may move through cancellation states before removal completes

* Start with one test Source and one small transfer before using the feature at scale
* Use clear connection names so users can identify the right Petrel Studio environment
* Confirm licensing early if the Exchange screen is empty or actions are blocked
* Check well identifiers before large imports or syncs
* Use scheduled processes only after a manual run succeeds as expected

FAQ

**Do I need a database connection before registering in Solo?**  
No. The Solo registration step is independent, although the product may still notify you if no database connection is configured.

**Can I have more than one Petrel Studio connection?**  
Yes. Multi-connection support allows up to 10 Petrel Studio connections per Solo Service in supported versions.

**Can I delete a Source completely?**  
You remove it from the current project. It remains available more broadly unless removed through other administrative steps.