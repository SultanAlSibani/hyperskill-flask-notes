#!/usr/bin/env bash
send_report(){
    echo "Report for $1" > report.txt
}
add_service(){
    echo "Service: $1" >> report.txt
}
send_report "$1"
add_service "$2"
add_service "$3"
echo "Arguments received: $#"