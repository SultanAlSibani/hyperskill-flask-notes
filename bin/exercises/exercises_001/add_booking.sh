#!/usr/bin/env bash
save_booking(){
    echo "$2" "$1" >> bookings.txt
    echo "Saved booking for $1"
}
save_booking "$1" "$2"