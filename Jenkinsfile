pipeline {
    agent any

    options {
        timeout(time: 30, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    triggers {
        pollSCM('* * * * *')
    }

    environment {
        // ВАЖНО: Укажите точный путь к вашему python.exe (узнать: where python)
        PYTHON_EXE = 'C:\\Users\\ВашеИмя\\AppData\\Local\\Programs\\Python\\Python312\\python.exe'
        // Полный путь к PowerShell (стандартный для Windows)
        PS_EXE = 'C:\\Windows\\System32\\WindowsPowerShell\\v1.0\\powershell.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                // Вызываем PowerShell через bat, передавая полный путь
                bat """
                    "${PS_EXE}" -NoProfile -ExecutionPolicy Bypass -Command ^
                    "& { Write-Host 'Using Python: ${PYTHON_EXE}'; & '${PYTHON_EXE}' -m venv .venv; & '.venv\\Scripts\\Activate.ps1'; & '${PYTHON_EXE}' -m pip install --upgrade pip; & '${PYTHON_EXE}' -m pip install -r requirements.txt }"
                """
            }
        }

        stage('Run tests') {
            steps {
                bat """
                    "${PS_EXE}" -NoProfile -ExecutionPolicy Bypass -Command ^
                    "& { & '.venv\\Scripts\\Activate.ps1'; & '${PYTHON_EXE}' -m pytest --tracing=retain-on-failure }"
                """
            }
        }
    }

    post {
        failure {
            archiveArtifacts artifacts: 'test-results/**', allowEmptyArchive: true
        }
        always {
            archiveArtifacts artifacts: 'test-results/**', allowEmptyArchive: true
        }
    }
}