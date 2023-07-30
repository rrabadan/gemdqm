# gemdqm-dev

Development of GEM Local DQM.

Based on CMSSW DQM and official DQM GUI 
    
- a docker image for the CMSSW histogram producer

- one docker image for the DQM GUI

- orchestration using docker compose

Project structure

```
.
├── dqmgui/
├── processor/
└── docker-compose.yaml
```

## CMS DQM GUI

Confuring and setting up the GEM DQM GUI as described in:

- [ ] [DQMGui for users](https://twiki.cern.ch/twiki/bin/viewauth/CMS/DQMGuiForUsers)
    
- [ ] [CMSDMWM Deployments](https://github.com/dmwm/deployment)

`dqmgui` folder contains the DQM Gui `Dockerfile` and the configurations and definitions specific for the GEM Local DQM

`dqmgui/python` folder contains the GEM Local workspaces and layout definitions.

`dqmgui/style` folder contains the renderers for the GEM histograms.

`dqmgui/install.sh` and `dqmgui/run.sh` builds the GUI and starts it.

## Adding GEM-specific compiled code to a CMSSW light-weight container

The GEM DQM specific (compiled) code can be added to the CMSSW light-weight images. This strategy allows to run the GEM DQM producers at starting of the container.

We can accomplish this by adding an extra stage to a CI pipeline which builds a container image that includes all requirements needed to run the code.

Based on the code from the official GEM DPG repository

- [ ] [gemsw (QC8 and testbeam)](https://github.com/gem-sw/gemsw)

For now a private gitlab repository is used to push the GEM DQM-specific changes (e.g ME0stack, GE21 QC8) and running the CI pipeline for the image building and pushing to the dedicated container registry:

- [ ] [gemsw (gitlab mirror)](https://gitlab.cern.ch/rrabadan/gemsw)

- [ ] [images](https://gitlab.cern.ch/rrabadan/gemsw/container_registry/)

## docker-compose

Orchestration is done using docker-compose

`docker-compose.yml` defines three services

- `cvmfs`: First, a container, the `cvmfs-automounter` is started that mounts CVMFS, and then this container provides the CVMFS mount to the proccesor container.

- `gui`: It builds and run the image defined in `dqmgui/Dockerfile`. A docker volume named `idxgui` is linked to the GUI's database (also called the index) where new root files (containing histograms) are uploaded. 

- `processor`: It is the service that runs the CMSSW job that produces and fills the histograms. Ideally there will be one container per run. A data source folder (where the raw data is put) is mounted into the container to have acces to the raw data inside the container.

Another docker volume common to `gui` and `process` services is used to temporarely store the root files produced by the dqm client before uploading it to the index's GUI.

`.env` file defines the names and paths of the volumes. 

## Installing and running the DQM

Docker needs to be installed, check official Docker documentation for the installation instructions.

- [ ] [Install Docker Engine](https://docs.docker.com/engine/install/)

To install and run the GUI

```
git clone https://gitlab.cern.ch/rrabadan/gemdqm-dev.git
cd gemdqm-dev
docker compose up -d cvmfs gui
```

The GUI should be accesible at `http://localhost:8070/dqm/online-dev/`

To start a processor service:

```
docker compose run -i --rm processor
```

Inside the container

```
cmsRun gemsw/DQM/python/ge21qc8_dqmclient_cfg.py inputFiles=file:/path/to/fed1/rawfile,file:/path/to/fed2/rawfile runNumber=<run> updir=$DQMDATA 
```

or 

```
docker compose run --rm -d bash -c "./scripts/dqmStartRun.sh runNunmber minEventsPerFile"
```

After processing is done, the new rootfile can be uploaded to the index's GUI by running

`docker compose exec gui bash -c "source /code/testGui/current/apps/dqmgui/128/etc/profile.d/env.sh && visDQMUpload $DQMDATA/upload/FILENAME.root`
