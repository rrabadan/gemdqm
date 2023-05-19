#!/bin/bash

cd $WDIR
source /cvmfs/cms.cern.ch/cmsset_default.sh
cd $WDIR/$CMSSW_RELEASE/src
cmsenv

/bin/bash "$@"
