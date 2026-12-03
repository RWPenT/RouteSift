# RouteSift

RouteSift is a cross-platform Python command-line tool for authorized directory and subdomain discovery.

It uses Python's standard library at runtime and supports 1 to 20 parallel workers, with 10 workers by default. A pause can be set globally between request starts; Enter keeps the pause at zero seconds.

## Install with pipx

Install pipx with Python 3.11 or newer. The package manager commands below also install Git, which is needed to clone the repository.

### Kali Linux, Debian, and Ubuntu

~~~sh
sudo apt update
sudo apt install git pipx
pipx ensurepath
~~~

### Fedora

~~~bash
sudo dnf install git pipx
pipx ensurepath
~~~

### macOS

Install [Homebrew](https://brew.sh/) first if it is not already installed, then run:

~~~bash
brew install git pipx
pipx ensurepath
~~~

### Windows PowerShell

Install Python 3.11 or newer from [python.org](https://www.python.org/downloads/) if needed. Install Git with `winget` (or use the [Git for Windows installer](https://git-scm.com/install/windows)):

~~~powershell
winget install --id Git.Git -e --source winget
py -m pip install --user pipx
py -m pipx ensurepath
~~~

Close and reopen the terminal after `pipx ensurepath` so the updated `PATH` takes effect. Other Linux distributions should install Git and pipx with their package manager; see the [official pipx installation guide](https://pipx.pypa.io/stable/how-to/install-pipx.html) for distribution-specific options.

For WSL, use the instructions for the Linux distribution installed inside WSL. If Python came from the Microsoft Store on Windows, replace `py` in the commands above with `python3`.

### Clone and install RouteSift

Once Git and pipx are installed, run these commands from a terminal:

~~~sh
git clone https://github.com/RWPenT/RouteSift.git
cd RouteSift
pipx install .
routesift
~~~

After installation, `routesift` is available from any directory.

## Install from a checkout

Use Python 3.10 or newer.

~~~sh
python -m venv .venv
~~~

Windows PowerShell:

~~~powershell
.venv\Scripts\Activate.ps1
python -m pip install -e .
routesift
~~~

Linux or macOS:

~~~sh
source .venv/bin/activate
python -m pip install -e .
routesift
~~~

After installing the project in editable mode, `python -m routesift` from the repository root also opens the menu.

## Directory Search

Enter a base URL, then select any number of extension wordlists, API routes, or JSON paths. Press Enter at the wordlist prompt to use only src/routesift/data/wordlists/directories.txt. When additional lists are selected, RouteSift scans directories.txt and each selected list under src/routesift/data/wordlists/file_paths/.

The status filter accepts individual codes such as 403 and groups such as 3xx or 4xx. Press Enter to display every HTTP response code. Redirects are shown without following them.

The parallel worker prompt accepts 1 to 20; press Enter to use 10. Choose 1 for sequential requests. The pause prompt accepts integers or decimal seconds. With multiple workers, the pause is the minimum interval between starting any two requests globally, not a delay per worker. ETA is based on the scan's measured completion rate.

## Subdomain Search

Enter a domain name. RouteSift checks candidate names from src/routesift/data/wordlists/subdomains.txt using the operating system's DNS resolver. The same 1 to 20 worker setting applies to DNS lookups. Before scanning, it checks three random names to identify possible wildcard DNS; matching results are labeled as possible wildcard rather than hidden.

The progress display shows the completed count, percentage, and estimated remaining time. ETA uses the observed completion rate, which reflects the worker count and selected pause.

## Wordlist sources

Imported wordlist sources, filtering notes, and license notices are documented in src/routesift/data/wordlists/SOURCES.md and src/routesift/data/wordlists/licenses/.

Run scans only against domains and systems you own or have permission to assess.
