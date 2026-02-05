# !/usr/bin/env python3
import os
import datetime
import getpass
import os
import smtplib
import sys
import webbrowser

import pyttsx3
import speech_recognition as sr
import p as gpt
import gui
# from g import search_video
import pg as run
print("Initializing Chatbot Assistant....")
master ="Admin"

engine = pyttsx3.init()
voices = engine.getProperty("voices")
engine.setProperty("voice", voices[1].id)

popular_websites = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "wikipedia": "https://www.wikipedia.org",
    "amazon": "https://www.amazon.com",
}
search_engines = {
    "google": "https://www.google.com",
    "youtube": "https://www.youtube.com",
    "bing": "https://www.bing.com",
    "spotify" :"https://open.spotify.com"
}


def open_url(url):
    webbrowser.open(url)
    chrome_path = r"open -a /Applications/Google\ Chrome.app %s"
    webbrowser.get(chrome_path).open(url)


def search(search_query, search_engine):
    if search_engine=="https://open.spotify.com":
        open_url(f"https://open.spotify.com/{search_query}")
    else:
        open_url(f"https://www.google.com/search?q={search_query}")

def speak(text):
    gui.speak(text)
    engine.say(text)
    engine.runAndWait()


def print_and_speak(text):
    print(text)
    speak(text)


def wish_me():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning " + master)
    elif hour < 18:
        speak("Good Afternoon " + master)
    else:
        speak("Good Evening " + master)

    # speak("Hey I am Assistant. How may I help you")


# This is where our programme begins....


def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        r.pause_threshold = 0.5
        r.energy_threshold = 300
        """The default value as per speech_recognition documentation.
        Increase if application stops responding. and decrease if
        assistant doesn't execute any command and just says next
        command sir."""

        audio = r.listen(source,5,3)

    print("Recognizing....")
    query = ""
    try:
        query = str(r.recognize_google(audio, language="en-in"))
        print("User said: "+ query) 
    except sr.UnknownValueError:
        print("Sorry could you please try again?")

    except Exception as e:
        print(e)
        print("Say that again, please?")

    return query


speak("Initializing Chatbot Assistant....")
wish_me()


def execute_the_command_said_by_user():
    query = take_command().lower()
    print("Query:",query)
    # logic for executing basic tasks
    if "date" in query:


        print_and_speak(f"{datetime.datetime.now():%A, %B %d, %Y}")
    elif "time" in query:
        print_and_speak(f"{datetime.datetime.now():%I %M %p}")
    elif "how are you" in query:
        print_and_speak(f"i am good sir")
    elif "hello" in query or "hi" in query or "hey" in query:
        speak("Hey there!")
    elif "see you" in query or "goodbye" in query or "bye" in query:
        speak("See you later!")
    elif "nice" in query and "meet" in query:
        speak("The pleasure is all mine!")
    elif "learn" in query and "coding" in query:
        speak("Start by typing: 'How to learn coding' on Google.")
    elif "refund" in query and "i" in query:
        speak("We don't offer refunds for free education.")
    elif "how" in query and "are" in query and "you" in query:
        speak("I'm great! Thanks for asking.")
    elif "linux" in query and "different" in query and "other" in query:
        speak("Linux is a free and open-source operating system that is based on Unix. It is different from other operating systems like Windows and macOS in that it is highly customizable and has a large community of developers who contribute to its development.")
    elif "different" in query and "distributions" in query and "linux" in query:
        speak("There are many different distributions of Linux, each with its own set of features and benefits. Some of the most popular distributions include Ubuntu, Debian, Fedora, CentOS, and Arch Linux.")
    elif "install" in query and "software" in query and "linux" in query:
        speak("Installing software on Linux is typically done through a package manager, which is a tool that helps you download and install software from a centralized repository. The specific commands for installing software will depend on the distribution of Linux you are using.")
    elif "linux" in query and "different" in query and "other" in query:
        speak("Linux is a free and open-source operating system that is based on Unix. It is different from other operating systems like Windows and macOS in that it is highly customizable and has a large community of developers who contribute to its development.")
    elif "linux" in query and "update" in query:
        speak("Updating your Linux system is typically done through the package manager as well. You can use the command line to update your system by running the appropriate commands, such as 'sudo apt update' and 'sudo apt upgrade' for Ubuntu.")
    elif "linux" in query and "file" in query:
        speak("The Linux file system is organized into a hierarchical structure, with the root directory ('/') at the top. You can navigate through the file system using the command line or a graphical file manager. The most common commands for navigating the file system include 'cd' to change directories and 'ls' to list the contents of a directory.")
    elif "command" in query and "line" in query:
        speak("To access the command line on Linux, you can open a terminal window from the applications menu or by using the keyboard shortcut 'Ctrl + Alt + T'. From there, you can enter commands to interact with the system.")
    elif "customize" in query and "desktop" in query and "environment" in query:
        speak("Linux is a free and open-source operating system that is based on Unix. It is different from other operating systems like Windows and macOS in that it is highly customizable and has a large community of developers who contribute to its development.")
    elif "install" in query and "drivers" in query:
        speak("The process of installing drivers on Linux depends on the type of hardware you are using. Some drivers are included in the Linux kernel, while others may need to be downloaded and installed separately. You can use the command line or a graphical interface to install drivers on Linux.")
    elif "access" in query and "shared" in query and "files" in query and "network" in query:
        speak("To access shared files on a Windows network from Linux, you can use the Samba tool. Samba allows Linux systems to communicate with Windows systems and access shared files and folders.")
    elif "information" in query and "my" in query and "system" in query:
        speak("To find information about your Linux system, you can use the 'uname' command to display information about the kernel version and system architecture. You can also use the 'lsb_release' command to display information about the Linux distribution you are using.")
    elif "mount" in query and "usb" in query and "linux" in query:
        speak("To mount a USB drive on Linux, you can use the 'mount' command. First, plug in the USB drive and then use the 'fdisk -l' command to identify the drive. Then, use the 'mount' command to mount the drive to a specific directory.")
    elif "create" in query and "user" in query:
        speak("To create a new user account on Linux, you can use the 'adduser' command. The command will prompt you for information about the new user, including their username and password.")
    elif "change" in query and "hostname" in query:
        speak("To change the hostname of your Linux system, you can edit the '/etc/hostname' file and change the hostname to the desired name. You may also need to edit the '/etc/hosts' file to update the hostname.")
    elif "network" in query and "issues" in query:
        speak("To troubleshoot network connectivity issues on Linux, you can use a variety of tools including 'ping' to test network connectivity, 'ifconfig' to check network interfaces, and 'netstat' to view network connections. You can also check log files for error messages related to network connectivity.")
    elif "open" in query:
        speak("Is it an app or website")
        text = take_command().lower()
        if 'app' in text:
            run.func(query.split()[-1])
        else:
            try:
                open_url(popular_websites[query.split()[-1]])
            except:  # If the website is unknown
                search(query.split("open")[-1] ,search_engines["google"])
   
    elif "nothing" in query or "abort" in query or "stop" in query:
        speak("okay")
        speak("Bye Sir, have a good day.")
        sys.exit()
    elif "bye" in query:
        speak("Bye Sir, have a good day.")
        sys.exit()
def exe():
    query = gui.store_value()
    # logic for executing basic tasks
    if "date" in query:
        print_and_speak(f"{datetime.datetime.now():%A, %B %d, %Y}")
    elif "time" in query:
        print_and_speak(f"{datetime.datetime.now():%I %M %p}")
    elif "how are you" in query:
        print_and_speak(f"i am good sir")
    elif "hello" in query or "hi" in query or "hey" in query:
        print_and_speak("Hey there!")
    elif "see you" in query or "goodbye" in query or "bye" in query:
        print_and_speak("See you later!")
    elif "nice" in query and "meet" in query:
        print_and_speak("The pleasure is all mine!")
    elif "learn" in query and "coding" in query:
        print_and_speak("Start by typing: 'How to learn coding' on Google.")
    elif "refund" in query and "i" in query:
        print_and_speak("We don't offer refunds for free education.")
    elif "how" in query and "are" in query and "you" in query:
        print_and_speak("I'm great! Thanks for asking.")
    elif "linux" in query and "different" in query and "other" in query:
        print_and_speak("Linux is a free and open-source operating system that is based on Unix. It is different from other operating systems like Windows and macOS in that it is highly customizable and has a large community of developers who contribute to its development.")
    elif "different" in query and "distributions" in query and "linux" in query:
        print_and_speak("There are many different distributions of Linux, each with its own set of features and benefits. Some of the most popular distributions include Ubuntu, Debian, Fedora, CentOS, and Arch Linux.")
    elif "install" in query and "software" in query and "linux" in query:
        print_and_speak("Installing software on Linux is typically done through a package manager, which is a tool that helps you download and install software from a centralized repository. The specific commands for installing software will depend on the distribution of Linux you are using.")
    elif "linux" in query and "different" in query and "other" in query:
        print_and_speak("Linux is a free and open-source operating system that is based on Unix. It is different from other operating systems like Windows and macOS in that it is highly customizable and has a large community of developers who contribute to its development.")
    elif "linux" in query and "update" in query:
        print_and_speak("Updating your Linux system is typically done through the package manager as well. You can use the command line to update your system by running the appropriate commands, such as 'sudo apt update' and 'sudo apt upgrade' for Ubuntu.")
    elif "linux" in query and "file" in query:
        print_and_speak("The Linux file system is organized into a hierarchical structure, with the root directory ('/') at the top. You can navigate through the file system using the command line or a graphical file manager. The most common commands for navigating the file system include 'cd' to change directories and 'ls' to list the contents of a directory.")
    elif "command" in query and "line" in query:
        print_and_speak("To access the command line on Linux, you can open a terminal window from the applications menu or by using the keyboard shortcut 'Ctrl + Alt + T'. From there, you can enter commands to interact with the system.")
    elif "customize" in query and "desktop" in query and "environment" in query:
        print_and_speak("Linux is a free and open-source operating system that is based on Unix. It is different from other operating systems like Windows and macOS in that it is highly customizable and has a large community of developers who contribute to its development.")
    elif "install" in query and "drivers" in query:
        print_and_speak("The process of installing drivers on Linux depends on the type of hardware you are using. Some drivers are included in the Linux kernel, while others may need to be downloaded and installed separately. You can use the command line or a graphical interface to install drivers on Linux.")
    elif "access" in query and "shared" in query and "files" in query and "network" in query:
        print_and_speak("To access shared files on a Windows network from Linux, you can use the Samba tool. Samba allows Linux systems to communicate with Windows systems and access shared files and folders.")
    elif "information" in query and "my" in query and "system" in query:
        print_and_speak("To find information about your Linux system, you can use the 'uname' command to display information about the kernel version and system architecture. You can also use the 'lsb_release' command to display information about the Linux distribution you are using.")
    elif "mount" in query and "usb" in query and "linux" in query:
        print_and_speak("To mount a USB drive on Linux, you can use the 'mount' command. First, plug in the USB drive and then use the 'fdisk -l' command to identify the drive. Then, use the 'mount' command to mount the drive to a specific directory.")
    elif "create" in query and "user" in query:
        print_and_speak("To create a new user account on Linux, you can use the 'adduser' command. The command will prompt you for information about the new user, including their username and password.")
    elif "change" in query and "hostname" in query:
        print_and_speak("To change the hostname of your Linux system, you can edit the '/etc/hostname' file and change the hostname to the desired name. You may also need to edit the '/etc/hosts' file to update the hostname.")
    elif "network" in query and "issues" in query:
        print_and_speak("To troubleshoot network connectivity issues on Linux, you can use a variety of tools including 'ping' to test network connectivity, 'ifconfig' to check network interfaces, and 'netstat' to view network connections. You can also check log files for error messages related to network connectivity.")
    elif "open" in query.lower():
        print_and_speak("Is it an app or website")    
        text = take_command().lower()
        if 'app' in text:
            run.func(query.split()[-1])
        else:
            try:
                open_url(popular_websites[query.split()[-1]])
            except:  # If the website is unknown
                search(query.split("open")[-1] ,search_engines["google"])
   
    elif "nothing" in query or "abort" in query or "stop" in query:
        print_and_speak("okay")
        print_and_speak("Bye Sir, have a good day.")
        sys.exit()
    elif "bye" in query:
        print_and_speak("Bye Sir, have a good day.")
        sys.exit()
    elif query.strip() != '':
        speak(gpt.open(query))
gui.set_speak_command(execute_the_command_said_by_user)
gui.set_btn(exe)
gui.mainloop()
