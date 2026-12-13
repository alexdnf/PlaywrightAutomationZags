pipeline {
    agent any

    options {
        // Таймаут на всю сборку — аналог timeout-minutes: 30 из GitHub Actions
        timeout(time: 30, unit: 'MINUTES')
        // Хранить только последние 10 сборок, чтобы не забивать диск
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    triggers {
        // Проверять изменения в репозитории каждые 5 минут (аналог on: push, но через опрос)
        // Если не нужно — просто удалите или закомментируйте этот блок
        pollSCM('H/5 * * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                // Аналог actions/checkout@v4 — клонирует ваш репозиторий
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                // Создаём виртуальное окружение и ставим зависимости
                // (если хотите использовать глобальный Python, удалите строки с venv)
                bat '''
                    python3 -m venv .venv
                    call . .venv/bin/activate.bat
                    python -m pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run tests') {
            steps {
                // Запуск тестов Playwright
                bat '''
                    call . .venv/bin/activate.bat
                    pytest --tracing=retain-on-failure
                '''
            }
        }
    }

    post {
        failure {
            // Аналог actions/upload-artifact@v4 с if: failure()
            // Сохраняем трейсы и скриншоты при падении тестов
            archiveArtifacts artifacts: 'test-results/**', allowEmptyArchive: true
        }
        always {
            // Дополнительно сохраняем результаты всегда (удобно для отладки локально)
            archiveArtifacts artifacts: 'test-results/**', allowEmptyArchive: true
        }
    }
}