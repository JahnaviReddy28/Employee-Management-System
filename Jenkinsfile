
pipeline {
    agent any

    environment {
        APP_NAME = 'EmployeeManagement'
        APP_VERSION = '1.0'
        ENVIRONMENT = 'development'
        PYTHON = 'C:/Users/jahna/AppData/Local/Programs/Python/Python311/python.exe'
    }

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code from GitHub'
                checkout scm
            }
        }

        stage('Dependency Installation') {
            steps {
                echo 'Installing Python dependencies'
                bat '"%PYTHON%" --version'
                bat '"%PYTHON%" -m pip install -r requirements.txt'
            }
        }

        stage('Testing') {
            steps {
                echo 'Executing Python test cases'
                bat '"%PYTHON%" -m unittest test_app.py -v'
            }
        }

        stage('Build Verification') {
            steps {
                echo "Application Name: ${APP_NAME}"
                echo "Application Version: ${APP_VERSION}"
                echo "Environment: ${ENVIRONMENT}"

                bat '"%PYTHON%" app.py'
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: Employee Management CI Pipeline completed successfully!'
        }

        failure {
            echo 'FAILURE: Employee Management CI Pipeline failed. Please check the console output.'
        }
    }
}
