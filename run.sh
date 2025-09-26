#!/bin/bash
docker compose build
docker compose --env-file $1 up
