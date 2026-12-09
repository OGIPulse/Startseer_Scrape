# ROGII | Help Resources

Source: https://kb.solo.cloud/5.0+Switch+solobox+to+big+solobox

[Solo Box and WITSML Server](/Solo+Box+and+WITSML+Server)

Join Email List[Submit ticket](https://starsteer.atlassian.net/servicedesk/customer/portal/1)

Kaci Midoun

5.0 Switch solobox to big solobox

This guide converts a regular Solobox host into a BigSoloBox host from a prepared encrypted archive on public S3, and explains how to roll it back. The archive contains no database data. The main Solobox PostgreSQL database is kept as is, unless you explicitly ask to reset it.

## Before you start

* Run every command on the target Solobox host, as root or with `sudo`.
* The host is a working regular Solobox installed under `/srv/rogii`. The scripts always use this root.
* Docker with the Compose plugin (`docker compose`) and `openssl` are installed.
* The deployment script is idempotent: if a run fails halfway, fix the cause and run it again.

## Download the files

```
curl -fL -o bigsolobox.tar.gz.enc https://rogii-sre-dist-pub.s3.us-east-1.amazonaws.com/witsml/bigsolobox.tar.gz.enc
curl -fL -o deploy_solobox_instance.sh https://rogii-sre-dist-pub.s3.us-east-1.amazonaws.com/witsml/deploy_solobox_instance.sh
curl -fL -o rollback_to_regular_solobox.sh https://rogii-sre-dist-pub.s3.us-east-1.amazonaws.com/witsml/rollback_to_regular_solobox.sh
chmod +x deploy_solobox_instance.sh rollback_to_regular_solobox.sh
```

Always download fresh copies of the scripts before a deployment so you get the latest fixes.

## Deploy BigSoloBox

1. Run the deployment script:

   ```
   sudo ./deploy_solobox_instance.sh -a ./bigsolobox.tar.gz.enc
   ```
2. At the `Archive password:` prompt, enter the archive password: `ROGII-big-SOLOBOX`

   The password is only read interactively; it is never passed on the command line.
3. Wait for `Deployment completed successfully!`.

What the deployment script does

* Checks that the main PostgreSQL can start with its image (see [Main PostgreSQL from another major version](#Main-PostgreSQL-from-another-major-version)), before changing anything.
* Decrypts and extracts the archive to a temporary staging directory.
* Fills the archive templates with this host's values: database credentials, hostname, monitoring identity.
* Loads the Docker images embedded in the archive.
* Installs the BigSoloBox service files and Compose projects. The existing Solobox database connection string is preserved; the aggregator is moved to port 8080.
* Never stops, replaces or starts the main PostgreSQL, unless `--reset-main-postgres-data` is given.
* Starts the services in this order: `node_exporter`, `vmagent`, `postgres-synchronizer`, `postgres-wise`, `witsml-server`, `solobox`, `vector`, `loadbalancer`. A service that fails is retried once.

## Check the result

```
sudo docker ps --format "table {{.Names}}\t{{.Image}}\t{{.Status}}"
curl -sS -o /dev/null -w "aggregator: %{http_code}
" http://localhost:8080
curl -sS -o /dev/null -w "loadbalancer: %{http_code}
" http://localhost:80
```

All containers should be `Up`, and both endpoints should answer with an HTTP status code rather than a connection error.

## Main PostgreSQL from another major version

PostgreSQL cannot start on a data directory created by another major version, for example data from version 12 with a `postgres:17.5` image. Many older hosts still run PostgreSQL 12. Compare the two versions:

```
sudo cat /srv/rogii/postgres/postgres-data/PG_VERSION
sudo grep "image:" /srv/rogii/postgres/docker/docker-compose.yml
```

Both scripts run this check before they change anything:

| Situation | What the script does |
| --- | --- |
| Versions match | Continues normally. |
| Versions differ, PostgreSQL still runs on its old image | Deployment continues with a warning: the next restart of PostgreSQL will fail. |
| Versions differ, PostgreSQL is stopped | Stops with an error. Nothing is changed or stopped. |

If the main Solobox database does not need to be kept, start it empty instead of upgrading it. Add `--reset-main-postgres-data` to either script:

```
sudo ./deploy_solobox_instance.sh -a ./bigsolobox.tar.gz.enc --reset-main-postgres-data
sudo ./rollback_to_regular_solobox.sh --reset-main-postgres-data
```

The reset discards all data of the main Solobox database. Solobox starts with an empty database. The script asks you to type `RESET` to confirm.

With the flag, the script stops PostgreSQL, moves `/srv/rogii/postgres/postgres-data` aside to `postgres-data.old-<timestamp>`, creates an empty data directory with the same owner, and starts PostgreSQL. The new database gets the credentials from its Compose file, so the Solobox connection string keeps working. The old directory stays on disk; delete it when you no longer need it:

```
sudo rm -rf /srv/rogii/postgres/postgres-data.old-<timestamp>
```

If a script answers `Unknown option: --reset-main-postgres-data`, it is an old copy: download it again (see [Download the files](#Download-the-files)).

## Roll back to regular Solobox

```
sudo ./rollback_to_regular_solobox.sh
```

What the rollback script does

* Checks the main PostgreSQL version first; if it cannot start, the script stops before touching any service (see [Main PostgreSQL from another major version](#Main-PostgreSQL-from-another-major-version)).
* Stops the BigSoloBox Compose projects: `loadbalancer`, `witsml-server`, `postgres-wise`, `postgres-synchronizer`, `solobox`, `vector`, `vmagent`, `node_exporter`, `postgres`.
* Moves the aggregator back to port 80: `URLS=http://0.0.0.0:80`.
* Starts only the regular Solobox services: `node_exporter`, `postgres`, `vector`, `vmagent`, `solobox`.

## Troubleshooting

| Message | Cause and fix |
| --- | --- |
| `Failed to decrypt archive` | Wrong archive password, or an incomplete download. Check the password and download the archive again. |
| `Main postgres data is version X but … uses postgres Y` | See [Main PostgreSQL from another major version](#Main-PostgreSQL-from-another-major-version). |
| `Unresolved template placeholders found` | The host has no complete regular Solobox configuration under `/srv/rogii` to take values from. Install a regular Solobox first. |
| `Failed to start services after retry: …` | Look at the logs of that service, fix the cause, and run the deployment script again: `sudo docker compose -p <service> -f /srv/rogii/<service>/docker/docker-compose.yml logs --tail 100` |

The archive contains no database data. Make sure backups exist before any deployment, rollback or reset.