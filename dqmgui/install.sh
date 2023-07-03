#! /bin/bash

ARCH=slc7_amd64_gcc630
VER=HG2305c

if [ -z "$MY_UID" ]; then
    MY_UID=$(id -u cmsusr)
    echo "MY_UID variable not specified, defaulting to cmsusr user id ($MY_UID)"
fi

if [ -z "$MY_GID" ]; then
    MY_GID=$(id -g cmsusr)
    echo "MY_GID variable not specified, defaulting to cmsusr user group id ($MY_GID)"
fi

echo $PWD

mkdir /code/testGui
cd /code/testGui
git clone https://github.com/dmwm/deployment.git

cd /code/testGui/deployment
git reset --hard $VER
echo $PWD

rm /code/testGui/deployment/dqmgui/workspaces-online.py
cp -v /code/python/workspaces-online.py /code/testGui/deployment/dqmgui
cp -v /code/python/gemtestbeam-layouts.py /code/testGui/deployment/dqmgui/layouts

rm /code/testGui/deployment/dqmgui/style/*
cp -v /code/style/GEMTestBeamRenderPlugin.cc /code/testGui/deployment/dqmgui/style

cd /code/testGui
echo $PWD

$PWD/deployment/Deploy -A $ARCH -r "comp=comp" -R comp@$VER -t MYDEV -s "prep sw post" $PWD dqmgui/bare

source current/apps/dqmgui/128/etc/profile.d/env.sh
sed -i -e '/export keytab/,+7 s/^/## /' $PWD/current/config/dqmgui/manage
#sed -i -e 's/127.0.0.1/collector/g' current/config/dqmgui/server-conf-online.py

$PWD/current/config/dqmgui/manage -f online start "I did read documentation"

#su cmsusr -s /bin/bash "$@"
