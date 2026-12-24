#!/usr/bin/env bash
#Prints text to console
echo '1. Hello, world!'
#Prints several lines
echo -e '2. Hello, brother!' '\n   Pay your zakat'
#Makes the file executable
chmod +x intro.sh
#Prints the name of the script
echo "3. The name of the script is $0"
#Prints the arguments
echo "4. My name is $1"
echo "5. My age is $2"
#Prints the number of total arguments
echo "6. Number of arguments: $#"
#Functions
function_01(){
    echo "7. My name is $1, I'm $2"
}
function_01 "Sultan" 29
#Adds new content to file without overwriting
echo "8. This is a test" >> my_file.txt
#Adds new content to file with overwriting
echo "9. Life is a test" > life_file.txt
#Saves Error to a file
command "ERROR!" 2> ./tmp/log.txt
#Pipe operator: grep looks for all occurrences of "m"
echo -e "10. Hmm...\nBrr...\nMmm..." | grep "m"
#User's home directory
echo $HOME
#Creating variables
MY_VARIABLE="some value"
echo $MY_VARIABLE
#Export shell variable to environment variable
export MY_VARIABLE
#Unsetting a variable
unset $MY_VARIABLE
echo $MY_VARIABLE
#Prints a list of directories
echo $PATH
#Adds to path
PATH=$PATH:/path-to-your-directory
#Aliases are like shortcuts
alias rm="rm -i"
#Unsetting Aliases
unalias rm