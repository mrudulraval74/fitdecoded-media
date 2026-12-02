#!/bin/sh
# Three.js for engine/make_3d.mjs (3D objects). Chrome + Playwright are preinstalled in the cloud session.
set -e
cd "$(dirname "$0")"
[ -f node_modules/three/build/three.module.js ] && exit 0
npm i --no-save --silent three@0.170.0
echo "three ready"
