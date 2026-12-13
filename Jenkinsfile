pipeline {
    agent any

    options {
        timeout(time: 30, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    triggers {
        // Опрос локального репозитория каждую минуту (можно изменить)
        pollSCM('* * * * *')
    }

    environment {
        // ВАЖНО: Укажите здесь точный путь к вашему python.exe
        // Узнать его можно, выполнив в CMD от вашего пользователя: where python
        PYTHON_EXE = 'C:\\Users\\ВашеИмя\\AppData\\Local\\Programs\\Python\\Python315\\python.exe'
        // Путь к PowerShell (стандартный для Windows)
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
                powershell(
                    script: '''
                        Write-Host "Using Python: $env:PYTHON_EXE"
                        & $env:PYTHON_EXE -m venv .venv
                        & .venv\\Scripts\\Activate.ps1
                        & $env:PYTHON_EXE -m pip install --upgrade pip
                        & $env:PYTHON_EXE -m pip install -r requirements.txt
                    ''',
                    executable: "${env.PS_EXE}"
                )
            }
        }

        stage('Run tests') {
            steps {
                powershell(
                    script: '''
                        & .venv\\Scripts\\Activate.ps1
                        & $env:PYTHON_EXE -m pytest --tracing=retain-on-failure
                    ''',
                    executable: "${env.PS_EXE}"
                )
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