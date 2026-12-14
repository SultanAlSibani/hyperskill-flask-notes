#!/usr/bin/env bash
echo -e 'INFO: server started\nERROR: database offline\nINFO: booking saved\nERROR: payment failed' | grep "ERROR" > errors.txt