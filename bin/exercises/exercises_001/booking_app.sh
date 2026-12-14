#!/usr/bin/env bash
save_booking(){
    echo "$2 $1" >> bookings.txt
    echo "Booking saved for $1"
}
notify_customer(){
    send_sms "$1" 2> sms_errors.txt
}
show_bookings(){
    echo -e "2026-12-15 Omar\n2026-12-16 Sara" | grep "$1"
}
show_bookings "$2"
save_booking "$1" "$2"
notify_customer "$1"