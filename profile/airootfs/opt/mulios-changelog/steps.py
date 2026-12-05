STEPS = [
    {
        "scene": "welcome",
        "title": "Welcome to MuliOS",
        "description": [
            "This is release 26.12.06 stable.",
            "A short tour of what changed since A26.07.03S. It takes about a minute.",
        ],
    },
    {
        "scene": "installer",
        "title": "A sturdier installer",
        "description": [
            "The installer was rewritten under the hood, and the pages around it were reworked. Choosing a desktop is clearer now.",
            "Gaming, Code, AI, Study, Privacy and Casual profiles all install through one tested path, and the installer works hand in hand with MUpdate so a new system starts in sync.",
        ],
    },
    {
        "scene": "update",
        "title": "MUpdate checks before it changes anything",
        "description": [
            "MUpdate now verifies its Git source first, takes a backup, and keeps away from protected system paths.",
            "It can also update itself.",
        ],
    },
    {
        "scene": "look",
        "title": "A calmer start-up",
        "description": [
            "A boot splash now covers the wait while the system loads, and the login screen was redone to match.",
            "KDE System Settings ships as its own package, and the groundwork for theme variants is in place.",
        ],
    },
    {
        "scene": "taskmanager",
        "title": "Task Manager has a launcher",
        "description": [
            "It finally has its own launcher in the app menu.",
            "It asks for administrator rights only when it needs them, and the old bundled Node.js files are gone.",
        ],
    },
    {
        "scene": "kernel",
        "title": "Under the hood",
        "description": [
            "The kernel preset is now simply linux-mulios. It replaces linux-mulios-generic.",
            "The boot splash is built into the initramfs, and every change to the project is validated automatically before an ISO is built.",
        ],
    },
    {
        "scene": "ready",
        "title": "You’re ready",
        "description": [
            "MuliOS is a community project. Bug reports, ideas and fixes are welcome at github.com/MuliOS-dev/MuliOS-Arch.",
            "Thank you for using MuliOS.",
            "This window removes itself when you close it.",
        ],
    },
]
