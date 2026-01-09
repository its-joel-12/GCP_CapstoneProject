# Project Setup

## Step 1: Install Pyenv and Python 3.11.6

1.  **Install Pyenv:**
    Follow the instructions from the official pyenv GitHub repository:
    [https://github.com/pyenv/pyenv#installation](https://github.com/pyenv/pyenv#installation)

2.  **Install Python 3.11.6:**
    ```bash
    pyenv install 3.11.6
    ```

## Step 2: Set Local Python Version with Pyenv

1.  **Navigate to your project directory:**
    ```bash
    cd your-project-directory
    ```

2.  **Set the local Python version:**
    ```bash
    pyenv local 3.11.6
    ```

## Step 3: Initialize Poetry

1.  **Initialize Poetry:**
    ```bash
    poetry init
    ```

2.  **Create a virtual environment using the Pyenv Python version:**
    ```bash
    poetry env use $(pyenv which python)
    ```

3.  **Activate the Poetry shell (virtual environment):**
    ```bash
    poetry shell
    ```

4.  **Install project dependencies (if any are already defined in `pyproject.toml`):**
    ```bash
    poetry install
    ```

## Step 4: Install Apache Airflow

1.  **Install Apache Airflow using pip within the activated Poetry environment:**
    ```bash
    poetry run pip install apache-airflow
    ```


## Step 5: Google Cloud Platform Setup (if applicable)

1.  **Create a Google Cloud Project.**
2.  **Create a Service Account.**
3.  **Download the Service Account key as a JSON file.**
4.  **Enable the IAM API on your Google Cloud Project.**
5.  **(Optional) Install and log in to the Google Cloud CLI for easier debugging:**
    ```bash
    # Follow Google Cloud CLI installation instructions
    gcloud auth login
    ```

## Step 6: Airflow Database and Configuration

1.  **Initialize the Airflow database:**
    ```bash
    airflow db migrate
    ```

2.  **Set the Airflow home path in your `.envrc` file (if using `direnv` or similar):**
    ```bash
    echo "export AIRFLOW_HOME=~/airflow" >> .envrc
    # Or manually set the environment variable in your shell
    export AIRFLOW_HOME=~/airflow
    ```
    *(Replace `~/airflow` with your desired Airflow home directory)*

3.  **Configure SimpleAuth (for Airflow 3.0.0):**
    * Go to your `airflow.cfg` file (usually located in `$AIRFLOW_HOME`).
    * Uncomment the line `simple_auth_manager_passwords_file`.
    * Set the path to your passwords file:
        ```
        simple_auth_manager_passwords_file = ~/airflow/simple_auth_manager_passwords.json
        ```
        *(Adjust the path `~/airflow/simple_auth_manager_passwords.json` to your desired location)*

4.  **Create the SimpleAuth passwords file and add an initial user (e.g., "admin" with password "admin"):**
    ```bash
    echo '{"admin": "admin"}' > ~/airflow/simple_auth_manager_passwords.json
    ```
    *(Ensure the path matches the one set in `airflow.cfg`)*

## Step 7: Run Airflow Components

1.  **Start the Airflow Scheduler in detached mode:**
    ```bash
    airflow scheduler -D
    ```

2.  **Start the Airflow API Server in detached mode:**
    ```bash
    airflow api-server -D
    ```

3.  **Access the Airflow Web UI:**
    Open your web browser and navigate to `http://localhost:8080/`. You should now be able to log in using the credentials you configured (e.g., username: `admin`, password: `admin`).
