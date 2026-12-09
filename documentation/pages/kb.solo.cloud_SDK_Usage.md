# ROGII | Help Resources

Source: https://kb.solo.cloud/SDK+Usage

[Python SDK.](/Python+SDK.)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

SDK Usage

* Initialize the client:

  ```
  from rogii_solo import SoloClient

  solo_client = SoloClient(client_id='my-client-id', client_secret='my-client-secret')
  ```
* Set the project by name or UUID:

  ```
  projects = solo_client.projects.to_df() # See project list DataFrame

  solo_client.set_project_by_name('My project')

  # OR

  solo_client.set_project_by_id('5513a17d-bff5-4165-93e8-f1fba37cccba')
  ```
* Working with data:

  ```
  projects = solo_client.projects

  if not projects:
      raise Exception('Project list is empty.')
      
  projects_data = projects.to_dict()
  projects_df = projects.to_df()

  project = solo_client.project
  project_data = project.to_dict()
  project_df = project.to_df()

  wells = project.wells

  if not wells:
      raise Exception('Well list is empty.')

  wells_data = wells.to_dict()
  wells_df = wells.to_df()

  well = wells.find_by_name('Lateral')

  if not well:
      raise Exception('Well not found.')
      
  well_data = well.to_dict()
  well_df = well.to_df()
      
  well_trajectory = well.trajectory

  if not well_trajectory:
      raise Exception('Well trajectory is empty.')

  trajectory_data = well_trajectory.to_dict()
  trajectory_df = well_trajectory.to_df()
      
  target_lines = well.target_lines

  if not target_lines:
      raise Exception('Target line list is empty.')

  target_lines_data = target_lines.to_dict()
  target_lines_df = target_lines.to_df()

  target_line = well.starred_target_line or target_lines.find_by_name('Target line')

  if not target_line:
      raise Exception('Target line not found.')
    
  target_line_data = target_line.to_dict()
  target_line_df = target_line.to_df()

  nested_wells = well.nested_wells

  if not nested_wells:
      raise Exception('Nested well list is empty.')
      
  nested_wells_data = nested_wells.to_dict()
  nested_wells_df = nested_wells.to_df()

  nested_well = nested_wells.find_by_name('Nested well') or well.starred_nested_well

  if not nested_well:
      raise Exception('Nested well not found.')
      
  nested_well_data = nested_well.to_dict()
  nested_well_df = nested_well.to_df()

  nested_well_trajectory = nested_well.trajectory

  if not nested_well_trajectory:
      raise Exception('Nested well trajectory is empty.')

  trajectory_data = nested_well_trajectory.to_dict()
  trajectory_df = nested_well_trajectory.to_df()

  interpretations = well.interpretations

  if not interpretations:
      raise Exception('Interpretation list is empty.')
      
  interpretations_data = interpretations.to_dict()
  interpretations_df = interpretations.to_df()

  interpretation = well.starred_interpretation or interpretations.find_by_name('Interpretation')

  if not interpretation:
      raise Exception('Interpretation not found.')
      
  interpretation_data = interpretation.to_dict()
  interpretation_df = interpretation.to_df()

  interpretation_meta = interpretation_data['meta']
  interpretation_horizons = interpretation_data['horizons']
  interpretation_segments = interpretation_data['segments']

  horizons = interpretation.horizons

  if not horizons:
      raise Exception('Horizon list is empty.')
      
  horizons_data = horizons.to_dict()
  horizons_df = horizons.to_df()

  horizon = horizons.find_by_name('Horizon')

  if not horizon:
      raise Exception('Horizon not found.')

  horizon_data = horizon.to_dict()
  horizon_df = horizon.to_df()

  horizon_meta = horizon_data['meta']
  horizon_points = horizon_data['points']

  # Creating nested well
  well.create_nested_well(
      nested_well_name='New nested well',
      api='Nested well API',
      operator='Nested well Operator',
      xsrf=100000.0,
      ysrf=100000.0,
      kb=0.0,
      tie_in_tvd=0.0,
      tie_in_ns=0.0,
      tie_in_ew=0.0
  )
  ```