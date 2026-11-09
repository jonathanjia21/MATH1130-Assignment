# MATH1130-Assignment

## Windows setup

Install Python 3.13, Git, and Visual Studio Code. In PowerShell, from this folder:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

In VS Code, install the Microsoft Python and Jupyter extensions. Open a notebook,
click **Select Kernel**, and select the Python interpreter in `.venv`.
Run notebooks from this folder so they can find the CSV files.

To use JupyterLab in your browser instead:

```powershell
.\.venv\Scripts\python.exe -m jupyterlab
```

The virtual environment does not need to be activated when using these commands.
After installing Python or Git, restart your terminal to refresh its PATH.
