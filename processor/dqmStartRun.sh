#!/bin/bash

Help()
{
    # Display Help
    echo "Start DQM process"
    echo
    echo "Syntax: dqmStartRun [-h] [-n RUN] [-s STREAMLABEL]"
    echo "options:"
    echo "h     Print this Help."
    echo "n     run Number."
    echo "s     streamLabel."
    echo
}

setenv()
{
    cd $WDIR
    source /cvmfs/cms.cern.ch/cmsset_default.sh
    cd $WDIR/$CMSSW_RELEASE/src
    cmsenv
}

while getopts ":hn:s:" option; do
    case $option in
        h) Help; exit;;
        n) RUN=$OPTARG;;
        s) LABEL=$OPTARG;;
       \?) echo "Error: Invalid option"; exit;;
    esac
done

if [ ! "$RUN" ] || [ ! "$LABEL" ]; then
    echo "arguments -n and -s must be provided"
    Help
    exit 1
fi

setenv
cmsRun gemsw/Validation/python/me0_dqm_client_cfg.py runNumber=$RUN streamLabel=$LABEL runInputDir=$RAWDATA updir=$DQMDATA 
