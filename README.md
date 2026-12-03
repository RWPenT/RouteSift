# RouteSift

RouteSift is a cross-platform Python command-line tool for authorized directory and subdomain discovery.

It uses Python's standard library at runtime and supports 1 to 20 parallel workers, with 10 workers by default. A pause can be set globally between request starts; Enter keeps the pause at zero seconds.

## Install with pipx

### Kali Linux, Debian, and WSL

Install Git and pipx, then add pipx's app directory to `PATH`:

~~~sh
sudo apt update
sudo apt install git pipx
pipx ensurepath
~~~

Close and reopen the terminal so the updated `PATH` is available. Then clone RouteSift and install it:

~~~sh
git clone https://github.com/RWPenT/RouteSift.git
cd RouteSift
pipx install .
routesift
~~~

After installation, `routesift` is available from any directory. For other operating systems, install pipx using its official instructions, then run `pipx install .` from the cloned RouteSift directory.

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
