
pipeline {
    agent any

    environment {
        APP_NAME = 'EmployeeManagement'
        APP_VERSION = '1.0'
        ENVIRONMENT = 'development'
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
                bat 'python --version'
                bat 'python -m pip install -r requirements.txt'
            }
        }

        stage('Testing') {
            steps {
                echo 'Executing Python test cases'
                bat 'python -m unittest test_app.py -v'
            }
        }

        stage('Build Verification') {
            steps {
                echo 'Verifying Employee Management Application'
                echo "Application Name: ${APP_NAME}"
                echo "Application Version: ${APP_VERSION}"
                echo "Environment: ${ENVIRONMENT}"

                bat 'python app.py'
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
