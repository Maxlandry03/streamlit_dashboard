#!/bin/bash
set -e   # stop if any command fails

DOCKER_USER_PATH="ngahalandry3/data-apps"
V_TAG="MNLV1"

docker build -t "$DOCKER_USER_PATH:$V_TAG" .
docker push "$DOCKER_USER_PATH:$V_TAG"

echo "Done: $DOCKER_USER_PATH:$V_TAG"
