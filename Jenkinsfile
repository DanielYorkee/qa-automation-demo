pipeline {
    agent any

    stages {
        stage('Instalar dependencias') {
            steps {
                bat '''
                cd /d "C:/Users/dramirez/Desktop/Selenium sauce (conftest)"
                python -m pip install -r requirements.txt
                '''
            }
        }

        stage('Ejecutar tests') {
            steps {
                bat '''
                cd /d "C:/Users/dramirez/Desktop/Selenium sauce (conftest)"
                python -m pytest -v --html=report.html --self-contained-html tests/ui
                '''
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: '''
            C:/Users/dramirez/Desktop/Selenium sauce (conftest)/report.html,
            C:/Users/dramirez/Desktop/Selenium sauce (conftest)/screenshots/**/*.png
            ''', fingerprint: true
        }
    }
}