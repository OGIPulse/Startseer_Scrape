# ROGII | Help Resources

Source: https://kb.solo.cloud/Python+SDK+Setup

[Solo Cloud /](/Solo+Cloud) [Solo Cloud Management](/Solo+Cloud+Management)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

Python SDK Setup

# General description

**ROGII Solo** is a Python SDK that conveniently provides an access to the projects on Solo. It can be used by data scientists for retrieving the Solo objects, performing calculations and visualizations, and writing recalculated objects back to Solo.

**Download:** The latest version of SDK is available on [Python Package Index (PyPi)](https://pypi.org/project/rogii-solo/).

# Requirements

ROGII Solo requires Python 3.10.

# Installation

* Install the package using the `pip install rogii-solo` command.
* Generate access credentials on the [landing page](https://solo.cloud/credentials/python-sdk) and copy the initialization string.
* Initialize the client by pasting the initialization string in the constructor.
* Set the Solo project by name or UUID.

# Example

```
from rogii_solo import SoloClient

solo_client = SoloClient(client_id='my-client-id', client_secret='my-client-secret')
solo_client.set_project_by_name('My project')

project = solo_client.project
wells = project.wells

wells_data = wells.to_dict() # List of dicts
wells_df = wells.to_df() # Pandas DataFrame
```

For more information, see our [**Python SDK**](/Python+SDK) Page.

Please refer to the [Objects](#) page to see the list of available SDK objects, their attributes and methods. After that check out the [Usage](https://starsteer.atlassian.net/wiki/spaces/PS/pages/3792338993) page to find detailed usage examples.