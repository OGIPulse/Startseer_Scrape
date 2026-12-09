# ROGII | Help Resources

Source: https://kb.solo.cloud/SDK+Objects

# Hierarchy

SDK consists of Python objects united in the hierarchical structure which repeats the hierarchy of StarSteer:

```
SoloClient -> Project
Project -> Well
Well -> Trajectory
Well -> Interpretation
Well -> Target Line
Well -> Nested Well (Well Plan in StarSteer)
Well -> Log
Well -> Mudlog
Well -> Trace
Interpretation -> Horizon
Interpretation -> Earth Model
```

Only a limited list of objects is supported at this moment, however, we’re planning to increase their number in future releases.

# Generic attributes and methods

### Data retrieving

Each object has its own attributes and two methods for retrieving data:

* `to_dict()` returns data in Python's dictionary.
* `to_df()` returns data in Pandas DataFrame.

For some complex objects (**Interpretation** at this moment) both methods return data in Python's dictionary. However, the keys of this dictionary will consist of dictionary or DataFrame respectively.

### Measure units

By default SDK objects' attributes, which store convertable values, store them in SI units (meters, radians) whereas `to_dict` and `to_df` methods return data in project measure units (meters/feet, degrees).

However, there are some exceptions for these rules:

* Target line data is stored and returned in project units.
* Interpretation data is stored and returned in SI units.

We are aware of this inconsistency and planning to get rid of it in some of the future releases.

It is possible to return data in SI units using `to_dict` and `to_df` methods via `get_converted` boolean flag: `to_dict(get_converted=False)` and `to_df(get_converted=False)`

### Child objects lists

Each parent object have lists of child objects. Use a `parent.<items>` attribute to get them.

For example:

```
projects = solo_client.projects
wells = project.wells
target_lines = well.target_lines
nested_wells = well.nested_wells
```

Each object list has several methods for retrieving data:

* `to_dict()` works as described above.
* `to_df()` works as described above.
* `find_by_name('Object name')` returns object by exact name match.
* `find_by_id('ec005b00-3aa7-49f2-8ffa-46d88efb2547')` returns object by exact UUID match.

The `trajectory` and `some_object.points` objects does not have `find_by` methods.

The `find_by` methods return `None` if object not found, so make sure to check that object exists before refering to its attributes.

The `to_dict` and `to_df` methods return empty list/DataFrame respectively if there are no corresponding objects.

# Importing

To operate with SDK objects and methods, you need to import specific ones:

```
# Examlpes of importing
from rogii_solo.calculations.enums import EMeasureUnits
from rogii_solo.calculations.interpretation import get_segments, get_segments_with_dip
from rogii_solo.calculations.trajectory import calculate_trajectory
from rogii_solo.client import SoloClient
```

# SoloClient

### Attributes

* `projects`
* `project`

### Methods

* `set_project_by_id`
* `set_project_by_name`
* `set_project`

`set_project_by` methods raise `ProjectNotFoundException` if project not found.

`set_project` method raises `InvalidProjectException` if value is not an instance of the `Project` class.

### Examples

```
from rogii_solo import SoloClient

solo_client = SoloClient(client_id='my-client-id', client_secret='my-client-secret')
projects = solo_client.projects
projects_df = projects.to_df()
projects_df
```

|  | **uuid** | **name** | **measure\_unit** | **role** | **geo\_crs** | **accessed\_on** | **modified\_on** | **parent\_uuid** | **parent\_name** | **virtual** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | dd532f39-a007-4fc9-a962-a51e92a2642c | My Project | METER | MANAGER | None | 2023-02-20T11:56:29Z | 2023-02-20T11:56:29Z | None | None | None |
| 1 | 15c74343-54e9-490c-adad-34224c73e9d8 | Their Project | FOOT | VIEWER | None | 2022-09-14T14:34:13Z | 2022-03-09T16:16:56Z | None | None | Non |

```
solo_client.set_project_by_name('My project')

# OR

solo_client.set_project_by_id('dd532f39-a007-4fc9-a962-a51e92a26')

# OR

for project in projects:
    if project.measure_unit == 'METER':
        client.set_project(project)
        break
```

# Project

### Attributes

* `uuid`
* `name`
* `measure_unit`
* `wells`
* `typewells`
* `role`
* `geo_crs`
* `accessed_on`
* `modified_on`
* `parent_uuid`
* `parent_name`
* `virtual`

### Methods

* `create_well(name: str, operator: str, api: str, convergence: float, azimuth: float, kb: float, tie_in_tvd: float, tie_in_ns: float, tie_in_ew: float, xsrf_real: float, ysrf_real: float)`
* `create_typewell(name: str, operator: str, api: str, convergence: float, kb: float, tie_in_tvd: float, tie_in_ns: float, tie_in_ew: float, xsrf_real: float, ysrf_real: float)`

### Examples

```
project = client.project
project_df = project.to_df()
project_df
```

| **uuid** | **name** | **measure\_unit** | **role** | **geo\_crs** | **accessed\_on** | **modified\_on** | **parent\_uuid** | **parent\_name** | **virtual** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1cac4b5c-dbb0-43ab-923f-d0e1fc185520 | My project | METER | MANAGER | None | 2023-02-20T11:56:29Z | 2023-02-20T11:56:29Z | None | None | None |

```
well_data = {
    'name': 'North_Lateral',
    'operator': 'Arizona_Operator',
    'api': 'Lateral_API',
    'convergence': 9.4,
    'azimuth': 203,
    'kb': 77,
    'tie_in_tvd': 70,
    'tie_in_ns': 60,
    'tie_in_ew': 100,
    'xsrf_real': 333248634,
    'ysrf_real': 793745399,
}
project.create_well(**well_data)
```

# Well

### Attributes

* `uuid`
* `project`
* `name`
* `xsrf`
* `ysrf`
* `kb`
* `api`
* `operator`
* `azimuth`
* `convergence`
* `tie_in_tvd`
* `tie_in_ns`
* `tie_in_ew`
* `starred`
* `trajectory`
* `interpretations`
* `starred_interpretation`
* `target_lines`
* `starred_target_line`
* `nested_wells`
* `starred_nested_well`
* `logs`
* `mudlogs`
* `topsets`
* `starred_topset`
* `time_traces`
* `linked_typewells`

### Retreive Well Attributes

`data = well.attributes.to_dict()`  
`df = well.attributes.to_df()`

### Methods

* `create_nested_well(name: str, operator: str, api: str, xsrf: float, ysrf: float, kb: float, tie_in_tvd: float, tie_in_ns: float, tie_in_ew: float)`
* `create_target_line(name: str, origin_x: float, origin_y: float, origin_z: float, target_x: float, target_y: float, target_z: float)`
* `create_topset(name: str)`
* `create_log(name: str, points: DataList)`
* `update_meta(name: Optional[str] = None, operator: Optional[str] = None, api: Optional[str] = None, xsrf: Optional[float] = None, ysrf: Optional[float] = None, kb: Optional[float] = None, azimuth: Optional[float] = None, convergence: Optional[float] = None, tie_in_tvd: Optional[float] = None, tie_in_ns: Optional[float] = None, tie_in_ew: Optional[float] = None)`
* `replace_trajectory(md_uom: str, incl_uom: str, azi_uom: str, trajectory_stations: DataList)`

### Examples

```
wells = project.wells
wells_df = wells.to_df()
wells_df
```

|  | **uuid** | **name** | **xsrf** | **ysrf** | **kb** | **api** | **operator** | **azimuth** | **convergence** | **tie\_in\_tvd** | **tie\_in\_ns** | **tie\_in\_ew** | **starred** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1367abe0-0c57-45ea-84ca-78b98800d3a6 | 1 m | 1.000000e+02 | 1.000000e+02 | 0.000000 | Lateral API | Lateral Operator | 0.000000 | 0.000000 | 100.000000 | 100.000000 | 100.000000 | {'interpretation': '52e726e1-cfc7-435c-b742-0a... |
| 1 | a0b7b2cc-6ee0-47e7-b93f-d815f38c7026 | Andrey test Lateral1 | 1.640420e+06 | 1.968504e+06 | 400.000000 | Lateral API | Lateral Operator | 325.000000 | 10.000000 | 0.000000 | 0.000000 | 0.000000 | {'topset': '98b81c1a-a31f-4ca5-a18b-783fb278b7... |

```
well = project.wells.find_by_name('Lateral')
well_df = well.to_df()
well_df
```

|  | **uuid** | **name** | **xsrf** | **ysrf** | **kb** | **api** | **operator** | **azimuth** | **convergence** | **tie\_in\_tvd** | **tie\_in\_ns** | **tie\_in\_ew** | **starred** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | bb3ab69c-1fa1-46d6-8dfc-35e51837a37f | Lateral | 41.0 | 41.0 | 77.0 | API 678 | Operator 619 | 203.0 | 10.0 | 14.0 | 69.0 | 31.0 | {'target\_line': '0d907d90-9d23-4929-8bf0-91197... |

```
target_lines = well.target_lines
target_lines_df = target_lines.to_df()
target_lines_df
```

|  | **uuid** | **name** | **azimuth** | **delta\_tvd** | **delta\_vs** | **inclination** | **length** | **origin\_base\_corridor\_tvd** | **origin\_md** | **origin\_top\_corridor\_tvd** | **...** | **origin\_z** | **target\_base\_corridor\_tvd** | **target\_md** | **target\_top\_corridor\_tvd** | **target\_tvd** | **target\_vs** | **target\_x** | **target\_y** | **target\_z** | **tvd\_vs** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0d907d90-9d23-4929-8bf0-91197e77f4b6 | Starred Target Line | 325.0 | 19.469592 | -1789.922899 | 89.669745 | 3377.783663 | None | NaN | None | ... | -11094.203352 | None | NaN | None | 11190.672944 | -752611.242979 | 494598.992509 | 607720.620987 | -11113.672944 | 3004.267983 |
| 1 | 583e9fcf-c75f-4f05-a2b7-e899f2b6c63d | Target Line 922 | 45.0 | -300.000000 | -393.370795 | 125.264390 | 519.615242 | None | 11414.860738 | None | ... | 300.500000 | None | 12497.209289 | None | -523.500000 | -563.439821 | 400.500000 | 500.500000 | 600.500000 | -93.798689 |
| 2 | e76cbf91-0f1e-414e-ac0e-399d5551dd87 | Target Line | 45.0 | -300.000000 | -393.370795 | 125.264390 | 519.615242 | None | 11414.860738 | None | ... | 300.500000 | None | 12497.209289 | None | -523.500000 | -563.439821 | 400.500000 | 500.500000 | 600.500000 | -93.798689 |

```
well.create_nested_well(
    name='South Nested Well',
    operator='Operator',
    api=nested_well_name,
    xsrf=100000.0,
    ysrf=100000.0,
    kb=0.0,
    tie_in_tvd=0.0,
    tie_in_ns=0.0,
    tie_in_ew=0.0
)

well.create_target_line(
    name='Target_Line_Name',
    origin_x=100.5,
    origin_y=200.5,
    origin_z=300.5,
    target_x=400.5,
    target_y=500.5,
    target_z=600.5
)

well.create_topset('Topset Abby')

log_name = 'Log ROP 22 august'
log_points = [{'index': 0, 'value': 1}]
well.create_log(name=log_name, points=log_points)

well_data = well.to_dict()
well.update_meta(
    kb=well_data['kb'] + 10,
    xsrf=well_data['xsrf'] + 100,
    ysrf=well_data['ysrf'] + 100
)

data = [
    {
        "md":  0,
        "incl":  3.14,
        "azi":  6.1
    }, 
    {
        "md": 10,
        "incl": 1,
        "azi":  6.1
    }
]
well.replace_trajectory(md_uom='m', incl_uom='rad',azi_uom='rad', trajectory_stations=data)
```

# Interpretation

### Attributes

* `well`
* `uuid`
* `name`
* `mode`
* `owner`
* `properties`
* `format`
* `horizons`
* `earth_models`
* `assembled_segments`
* `starred_horizon_bottom`
* `starred_horizon_center`
* `starred_horizon_top`

### Methods

* `to_df()` and `to_dict()` return data in the following format:

```
{
    'meta': meta,
    'horizons': horizons,
    'segments': segments,
    'earth_models': earth_models
}
```

* `get_tvt_data(md_step: int = 1)`

### Examples

```
starred_interpretation = well.starred_interpretation
starred_interpretation_df = starred_interpretation.to_df()
starred_interpretation_df['meta']
```

|  | **uuid** | **name** | **mode** | **owner** | **format** | **properties** |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0bb606a7-d657-4c49-81cd-9c6aff9087d3 | Starred Interpretation | PUBLIC | 1102 | None | {'cutoff': 0, 'palette': 10, 'lightness': 0, '... |

```
starred_interpretation_df['horizons']
```

|  | **tvd** | **uuid** | **name** |
| --- | --- | --- | --- |
| 518b58b0-eea9-461b-8bd3-a93089af9955 | 11544.53678 | 518b58b0-eea9-461b-8bd3-a93089af9955 | Horizon 2 |
| 6870ef07-908d-4ce0-b2ff-367cabb54b13 | 11711.003009 | 6870ef07-908d-4ce0-b2ff-367cabb54b13 | Horizon 3 |
| ab686925-0b6a-48a4-bb9f-18d9b24073de | 11621.241807 | ab686925-0b6a-48a4-bb9f-18d9b24073de | Horizon |

```
starred_interpretation_df['segments']
```

|  | **boundary\_type** | **end** | **horizon\_shifts** | **md** | **start** | **uuid** | **x** | **y** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | -6.565696 | {'518b58b0-eea9-461b-8bd3-a93089af9955': {'end... | 11284.942670 | 0.000000 | 96262c61-3479-4653-8998-eefe73733134 | 0.000000 | 0.000000 |
| 1 | 1 | -18.912379 | {'518b58b0-eea9-461b-8bd3-a93089af9955': {'end... | 11511.000000 | -6.565716 | 409d5879-7344-465a-8e95-885e8b135294 | -118.576999 | 121.691845 |
| … | … | … | … | … | … | … | … | … |
| 17 | 1 | -235.854377 | {'518b58b0-eea9-461b-8bd3-a93089af9955': {'end... | 15613.183003 | -229.739775 | a80197de-1ce5-4ff8-a6d9-a95cea491424 | -2973.468880 | 3035.462413 |
| 18 | 1 | -254.643656 | {'518b58b0-eea9-461b-8bd3-a93089af9955': {'end... | 15967.500000 | -235.828791 | 1c852674-f856-4018-b11d-5c7c6f3109a9 | -3225.807992 | 3284.114186 |

```
horizons_with_tvt = starred_interpretation.get_tvt_data(10)
DataFrame(horizons_with_tvt)
```

|  | **azimuth** | **horizons** | **inclination** | **kb** | **md** | **tvt** | **vs\_azim** | **well\_name** | **x** | **y** | **z** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 310.882315 | [{'name': 'Horizon 2', 'tvdss': -11467.5367799... | 38.595042 | 77 | 11284.94267 | 11269.755585 | {'azimuth': 202.9999999999866, 'vs': 177.68156... | Lateral | -29.049579 | 218.681566 | -11192.755585 |
| 1 | 311.150889 | [{'name': 'Horizon 2', 'tvdss': -11467.4144332... | 39.205147 | 77 | 11290.00000 | 11273.812739 | {'azimuth': 202.9999999999866, 'vs': -137.1676... | Lateral | -31.447517 | 220.765673 | -11196.690392 |
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
| 557 | 312.000000 | [{'name': 'Horizon 2', 'tvdss': -11212.9780242... | 88.900000 | 77 | 16850.00000 | 11750.860123 | {'azimuth': 202.9999999999866, 'vs': -2189.713... | Lateral | -3907.907281 | 4096.029764 | -11419.301367 |
| 558 | 312.000000 | [{'name': 'Horizon 2', 'tvdss': -11212.8931235... | 88.900000 | 77 | 16854.00000 | 11751.021814 | {'azimuth': 202.9999999999866, 'vs': -2191.015... | Lateral | -3910.879312 | 4098.705793 | -11419.378157 |

# Horizon

### Attributes

* `uuid`
* `name`
* `points` is a list of trajectory points and calculated horizon TVD points.

### Examples

```
horizon = starred_interpretation.horizons.find_by_name('Horizon')
horizon_df = horizon.to_df()
horizon_df
```

|  | **uuid** | **name** |
| --- | --- | --- |
| 0 | ab686925-0b6a-48a4-bb9f-18d9b24073de | Horizon |

```
horizon_points = horizon.points
horizon_points_df = horizon_points.to_df()
horizon_points_df
```

|  | **md** | **tvd** |
| --- | --- | --- |
| 0 | 0.0 | NaN |
| 1 | 448.0 | NaN |
| ... | ... | ... |
| 167 | 16787.0 | 11264.620786 |
| 168 | 16854.0 | 11263.199108 |

# HorizonPoint

### Attributes

* `md`
* `tvd`

### Examples

```
horizon_point = horizon.points[167]
horizon_point_df = horizon_point.to_df()
horizon_point_df
```

|  | **md** | **tvd** |
| --- | --- | --- |
| 0 | 16787.0 | 11264.620786 |

# EarthModel

### Attributes

* `interpretation`
* `uuid`
* `name`
* `sections`

### Examples

```
earth_model = starred_interpretation.earth_models.find_by_name('My Earth Model')
earth_model_df = earth_model.to_df()
earth_model_df
```

|  | **uuid** | **name** |
| --- | --- | --- |
| 0 | fb8b686b-7be4-428b-a420-1d131667680f | My Earth Model |

# EarthModelSection

### Attributes

* `earth_model`
* `measure_units`
* `uuid`
* `md`
* `dip`
* `interpretation_segment`

### Examples

```
earth_model_sections = earth_model.sections
earth_model_sections_df = sections.to_df()
earth_model_sections_df
```

|  | **uuid** | **md** | **interpretation\_segment** |
| --- | --- | --- | --- |
| 0 | 3fd0a985-a77a-411e-a108-1fbac6238913 | 2118.00000 | 1 |
| 1 | 461ac4d4-3e2a-433b-8708-961ce9806375 | 2125.50000 | 1 |
| 2 | 39691ce4-14fd-46b8-9fbb-e142ff61949f | 2126.00000 | 1 |

# EarthModelLayer

### Attributes

* `earth_model_section`
* `measure_units`
* `uuid`
* `resistivity_vertical`
* `resistivity_horizontal`
* `tvt`
* `thickness`
* `anisotropy`

### Examples

```
earth_model_section = earth_model_sections[0]
layers = earth_model_section.layers
layers_df = layers.to_df()
layers_df
```

|  | **tvt** | **thickness** | **resistivity\_horizontal** | **anisotropy** |
| --- | --- | --- | --- | --- |
| 0 | nan | inf | 10.00000 | 1.00000 |
| 1 | 1903.13000 | 0.19000 | 215.00900 | 1.00000 |
| 2 | 1903.32000 | 0.07000 | 214.99400 | 1.00000 |
| 3 | 1903.39000 | 0.21000 | 198.32500 | 1.00000 |
| 4 | 1903.60000 | 0.19000 | 198.33600 | 1.00000 |
| 5 | 1903.79000 | 0.37000 | 198.23400 | 1.00000 |
| 6 | 1904.16000 | inf | 197.85500 | 1.00000 |

# Trajectory

### Examples

```
trajectory = well.trajectory
trajectory_df = well_trajectory.to_df()
trajectory_df
```

|  | **azim** | **incl** | **md** |
| --- | --- | --- | --- |
| 0 | 0.000000 | 0.000000 | 0.0 |
| 1 | 4.324926 | 0.006981 | 448.0 |
| 2 | 0.000000 | 0.001745 | 500.0 |
| ... | ... | ... | ... |
| 166 | 5.614724 | 1.562070 | 16692.0 |
| 167 | 5.619960 | 1.551598 | 16787.0 |
| 168 | 5.619960 | 1.551598 | 16854.0 |

# TrajectoryPoint

### Attributes

* `md`
* `incl`
* `azim`
* `measure_units`

### Examples

```
trajectory_point = well_trajectory[100]
trajectory_point_df = trajectory_point.to_df()
trajectory_point_df
```

|  | **md** | **incl** | **azim** |
| --- | --- | --- | --- |
| 0 | 11383 | 48.3 | 326.0 |

# Log

### Attributes

* `uuid`
* `name`
* `well`
* `points`

### Methods

* `to_df()`
* `to_dict()`
* `replace_points(points: DataList)`
* `update_meta(name: Optional[str] = None)`

### Examples

```
log = well.logs.find_by_name('GR')
log_df = log.to_df()
log_df
```

|  | **uuid** | **name** |
| --- | --- | --- |
| 0 | edb046e3-96ef-463a-bfe2-71fd1ae165a4 | GR |

```
log_points = log.points
log_points_df = log_points.to_df()
log_points_df
```

|  | **md** | **value** |
| --- | --- | --- |
| 0 | 34819.55492 | 102.12 |
| 1 | 34821.19534 | 98.68 |
| 2 | 34822.83576 | 103.00 |
| … | … | … |
| 2003 | 34824.47618 | 100.84 |
| 2004 | 34826.11660 | 100.00 |
| 2005 | 35288.71568 | 101.87 |

```
data = [
    {
        "value":  0,
        "index":  10
    }, 
    {
        "value": -999.25,
        "index": 20
    },
    {
        "value":  3,
        "index":  30
    }
]
log.replace_points(data)
```

`replace_points` method replaces points with the same MD, appends points with MD higher than the last existing point. Project units are sent as index units; value\_units are not sent.

```
log.update_meta(name='New name')
```

# LogPoint

### Attributes

* `md`
* `value`

### Examples

```
log_point = log_points[2]
log_point_df = log_point.to_df()
log_point_df
```

|  | **md** | **value** |
| --- | --- | --- |
| 0 | 34822.83576 | 103.00 |

# Mudlog

### Attributes

* `uuid`
* `name`
* `well`
* `logs`

### Examples

```
mudlog = well.mudlogs.find_by_name('Mudlog')
mudlog_logs = mudlog.logs
mudlog_logs_df = mudlog_logs.to_df()
mudlog_logs_df
```

|  | **MD** | **ROP in mudlog** | **GR in mudlog** | **ROP in mudlog** |
| --- | --- | --- | --- | --- |
| 0 | 1000.0 | NaN | 1000.0 | NaN |
| 1 | 2000.0 | 2000.0 | 2000.0 | 2000.0 |
| 2 | 3000.0 | 2500.0 | 3000.0 | 2500.0 |

```
first_mudlog_log = mudlog.logs[0]
log_df = first_mudlog_log.points.to_df()
log_df
```

|  | **md** | **value** |
| --- | --- | --- |
| 0 | 1000.0 | NaN |
| 1 | 2000.0 | 2000.0 |
| 2 | 3000.0 | 2500.0 |

# Nested Well

### Attributes

* `uuid`
* `well`
* `project`
* `name`
* `xsrf`
* `ysrf`
* `kb`
* `api`
* `operator`
* `azimuth`
* `convergence`
* `tie_in_tvd`
* `tie_in_ns`
* `tie_in_ew`
* `trajectory`
* `logs`
* `mudlogs`
* `starried`
* `topsets`
* `starred_topset`

### Methods

* `create_log(name: str, log_points: DataList)`
* `create_topset(name: str)`
* `update_meta(name: Optional[str] = None, operator: Optional[str] = None, api: Optional[str] = None, xsrf: Optional[float] = None, ysrf: Optional[float] = None, kb: Optional[float] = None, tie_in_tvd: Optional[float] = None, tie_in_ns: Optional[float] = None, tie_in_ew: Optional[float] = None)`
* `replace_trajectory(md_uom: str, incl_uom: str, azi_uom: str, trajectory_stations: DataList)`

### Examples

```
# see methods using for Well
```

# Typewell

### Attributes:

* `uuid`
* `project`
* `name`
* `xsrf`
* `ysrf`
* `kb`
* `api`
* `operator`
* `convergence`
* `tie_in_tvd`
* `tie_in_ns`
* `tie_in_ew`
* `trajectory`
* `starried`
* `topsets`
* `starred_topset`
* `logs`
* `mudlogs`
* `shift`

### Methods

* `create_log(name: str, log_points: DataList)`
* `create_topset(name: str)`
* `update_meta(name: Optional[str] = None, operator: Optional[str] = None, api: Optional[str] = None, xsrf: Optional[float] = None, ysrf: Optional[float] = None, kb: Optional[float] = None, convergence: Optional[float] = None, tie_in_tvd: Optional[float] = None, tie_in_ns: Optional[float] = None, tie_in_ew: Optional[float] = None)`

### Examples

```
# see methods using for Well
```

# Target Line

### Attributes

* `uuid`
* `name`
* `azimuth`
* `delta_tvd`
* `delta_vs`
* `inclination`
* `length`
* `origin_base_corridor_tvd`
* `origin_md`
* `origin_top_corridor_tvd`
* `origin_tvd`
* `origin_vs`
* `origin_x`
* `origin_y`
* `origin_z`
* `target_base_corridor_tvd`
* `target_md`
* `target_top_corridor_tvd`
* `target_tvd`
* `target_vs`
* `target_x`
* `target_y`
* `target_z`
* `tvd_vs`

### Examples

```
starred_target_line = well.starred_target_line
target_line_df = starred_target_line.to_df()
target_line_df
```

|  | **uuid** | **name** | **azimuth** | **delta\_tvd** | **delta\_vs** | **inclination** | **length** | **origin\_base\_corridor\_tvd** | **origin\_md** | **origin\_top\_corridor\_tvd** | **...** | **origin\_z** | **target\_base\_corridor\_tvd** | **target\_md** | **target\_top\_corridor\_tvd** | **target\_tvd** | **target\_vs** | **target\_x** | **target\_y** | **target\_z** | **tvd\_vs** |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0d907d90-9d23-4929-8bf0-91197e77f4b6 | Starred Target Line | 325.0 | 19.469592 | -1789.922899 | 89.669745 | 3377.783663 | None | None | None | ... | -11094.203352 | None | None | None | 11190.672944 | -752611.242979 | 494598.992509 | 607720.620987 | -11113.672944 | 3004.267983 |

# Topset

### Attributes

* `well`
* `uuid`
* `name`
* `starred_top_top`
* `starred_top_center`
* `starred_top_bottom`
* `tops`

### Methods

* `create_top(name: str, md: float)`

### Examples

```
topset = well.starred_topset
md = 11495
top_name = 'Top ' + str(md)
topset.create_top(name=top_name, md=float(md))
   
tops_df = topset.tops.to_df()
tops_df
```

|  | **uuid** | **name** | **md** |
| --- | --- | --- | --- |
| 0 | 11afb97f-b7a5-455f-a7df-34a45cd27f54 | STG1 | 16610.0 |
| 1 | 083e13c3-0a9d-423d-8077-d66a4315d3a0 | STG10 | 13530.0 |
| ... | ... | ... | ... |
| 64 | b7eef327-5200-4731-919f-8a995b8699db | Top 2 | 11474.0 |
| 65 | 07062bca-0e70-412a-8d25-a239d4ea44b0 | Top 11495 | 11495.0 |

# Top

### Attributes

* `topset`
* `measure_units`
* `uuid`
* `name`
* `md`

### Methods

* `to_df()`
* `to_dict()`
* `update_meta(name: str, md: float)`

### Examples

```
starred_top_top = topset.starred_top_top
starred_top_center = topset.starred_top_center
starred_top_bottom = topset.starred_top_bottom

top_df = starred_top_center.to_df()
top_df
```

|  | **uuid** | **name** | **md** |
| --- | --- | --- | --- |
| 0 | 73549150-460e-43b3-90ba-c1bc5920f041 | Top | 11426 |

```
top.update_meta(name='New name', md=2845)
```

Measured depth value in project units must be in [0; 100000] range when updating metadata.

# TimeTrace

### Attributes

* `well`
* `uuid`
* `name`
* `hash`
* `unit`
* `start_date_time_index`
* `last_date_time_index`
* `points`

### Examples

```
start_datetime = '2020-08-31T12:00:00Z'
end_datetime = '2022-06-10T12:17:43.000Z'

time_trace = well.time_traces.find_by_name('Bit depth')
time_trace_df = time_trace.to_df()
time_trace_df
```

|  | **uuid** | **name** | **hash** | **unit** | **start\_date\_time\_index** | **last\_date\_time\_index** |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | f93bf5a7-9755-4163-9c44-6d107967db4b | Bit depth | c153077e6401aafe7d5cd53031703b51 | m | 2020-09-01T10:00:00Z | 2020-09-13T10:53:19Z |

```
time_trace_points = time_trace.points
time_trace_points_df = time_trace_points.to_df(time_from=start_datetime, time_end=end_datetime)
time_trace_points_df
```

|  | **index** | **value** |
| --- | --- | --- |
| 0 | 2020-09-01T10:00:00.000Z | 661.08 |
| 1 | 2020-09-03T11:00:00.000Z | 661.16 |
| 2 | 2020-09-05T12:00:00.000Z | 661.24 |
| 3 | 2020-09-08T13:00:00.000Z | 661.32 |
| 4 | 2020-09-13T10:53:19.000Z | 661.41 |

# TimeTracePoint

### Attributes

* `index`
* `value`

### Examples

```
time_trace_point = time_trace_points[0]
time_trace_point_df = time_trace_point.to_df()
time_trace_point_df
```

|  | **index** | **value** |
| --- | --- | --- |
| 0 | 2020-09-01T10:00:00.000Z | 661.08 |

# CalcTrace

### Attributes

* `well`
* `uuid`
* `name`
* `hash`
* `start_date_time_index`
* `last_date_time_index`
* `points`
* `rac_codes`

### Examples

```
start_datetime = '2022-06-10T12:00:00Z'
end_datetime = '2022-06-10T13:50:00Z'

calc_trace = well.time_traces.find_by_name('Rig Activity')
calc_trace_df = calc_trace.to_df()
calc_trace_df
```

|  | **uuid** | **name** | **hash** | **start\_date\_time\_index** | **last\_date\_time\_index** |
| --- | --- | --- | --- | --- | --- |
| 0 | e3c996b6-9cdb-4876-ac99-0aab694b801a | Rig Activity | 2e4ae0788e59ca3508cb29088c36e95c | 2022-06-10T12:17:41Z | 2022-07-03T12:57:11Z |

```
rac_codes = calc_trace.rac_codes
rac_codes_df = rac_codes.to_df()
rac_codes_df
```

|  | **code** | **status** |
| --- | --- | --- |
| 0 | 0 | In Slips |
| 1 | 11 | In Slips-Pump |
| 2 | 21 | Drilling |
| 3 | 22 | Slide Drilling |
| 4 | 23 | Slide Oscilate Drilling |
| 5 | 31 | Reaming |
| 6 | 32 | Back Reaming |
| 7 | 50 | Static |
| 8 | 51 | Static-Rotate & Pump |
| 9 | 52 | Static-Pump |
| 10 | 53 | Static-Rotate |
| 11 | 54 | Surface Operations |
| 12 | 61 | Run In-Trip In |
| 13 | 62 | Run In-Pump |
| 14 | 63 | Run In-Rotate |
| 15 | 64 | Pull Up-Pump |
| 16 | 65 | Pull Up-Rotate |
| 17 | 66 | Pull Up-Trip Out |
| 18 | 98 | Unknown |
| 19 | 99 | Missing Input |

```
calc_trace_points = calc_trace.points
calc_trace_points_df = calc_trace_points.to_df(time_from=start_datetime, time_end=end_datetime)
calc_trace_points_df
```

|  | **start** | **end** | **value** |
| --- | --- | --- | --- |
| 0 | 2022-06-10T12:17:41Z | 2022-06-10T13:08:21Z | 54 |
| 1 | 2022-06-10T13:08:21Z | 2022-06-10T13:40:19Z | 21 |
| 2 | 2022-06-10T13:40:19Z | 2022-06-10T13:51:59Z | 54 |

# CalcTracePoint

### Attributes

* `start`
* `end`
* `value`

### Examples

```
calc_trace_point = calc_trace_points[0]
calc_trace_point_df = calc_trace_point.to_df()
calc_trace_point_df
```

|  | **start** | **end** | **value** |
| --- | --- | --- | --- |
| 0 | 2022-06-10T12:17:41Z | 2022-06-10T13:08:21Z | 54 |

# Comment

### Attributes

* `well`
* `comment_id`
* `name`
* `comment_boxes`

### Examples

```
comments = well.comments
comments_df = comments.to_df()
comments_df
```

|  | **comment\_id** | **name** |
| --- | --- | --- |
| 0 | 34664bbc-e560-4e82-8925-7f8268f579be | Comment 1 |
| 1 | 400a0f63-5064-4939-a2c7-05e7b5ddb920 | Comment 2 |

# CommentBox

### Attributes

* `comment`
* `measure_units`
* `commentbox_id`
* `text`
* `anchor_md`

### Examples

```
comment = comments[0]
comment_boxes = comment.comment_boxes
comment_boxes_df = comment_boxes.to_df()
comment_boxes_df
```

|  | **commentbox\_id** | **text** | **anchor\_md** |
| --- | --- | --- | --- |
| 0 | 3e277460-4156-496d-850c-48e64ab8b273 | Comment Text 1 | 2375.27559 |
| 1 | 7a31617e-393e-4cda-9fd5-bdeec1a08222 | Comment Text 2 | 2376.27559 |