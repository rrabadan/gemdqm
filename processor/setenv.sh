#! /bin/bash

CMSSW_RELEASE=CMSSW_12_1_0

cd $WDIR
source /cvmfs/cms.cern.ch/cmsset_default.sh
cd $WDIR/$CMSSW_RELEASE/src
cmsenv

echo $PWD

/bin/bash "$@"
