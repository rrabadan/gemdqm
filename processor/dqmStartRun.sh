#!/bin/bash

setenv()
{
    cd $WDIR
    source /cvmfs/cms.cern.ch/cmsset_default.sh
    cd $WDIR/$CMSSW_RELEASE/src
    cmsenv
}

setenv


echo "cmsRun gemsw/DQM/python/ge21qc8_dqmclient_cfg.py runNumber=$1 secFile=1 minEventsPerFile=$2 runInputDir=$RAWDATA updir=$DQMDATA"
cmsRun gemsw/DQM/python/ge21qc8_dqmclient_cfg.py runNumber=$1 secFile=1 minEventsPerFile=$2 runInputDir=$RAWDATA updir=$DQMDATA
