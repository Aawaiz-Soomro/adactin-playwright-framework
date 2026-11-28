// Declarative Jenkins pipeline (Windows agent, so steps use "bat")
pipeline {
    agent any

    // Trigger: check GitHub for new commits every 5 minutes (runs on push + on a schedule)
    triggers {
        pollSCM('H/5 * * * *')
    }

    environment {
        IMAGE_NAME     = 'adactin-playwright'
        CONTAINER_NAME = "adactin-tests-${BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                // Pull the code from the GitHub repository
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                bat 'docker build -t %IMAGE_NAME% .'
            }
        }

        stage('Run UI + API Tests in Docker') {
            steps {
                // If tests fail, mark the build failed but continue so reports are still published
                catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                    bat 'docker run --name %CONTAINER_NAME% %IMAGE_NAME%'
                }
            }
        }

        stage('Copy Results from Container') {
            steps {
                bat '''
                    docker logs %CONTAINER_NAME% > test-execution-log.txt 2>&1
                    docker cp %CONTAINER_NAME%:/app/allure-results ./allure-results
                    docker cp %CONTAINER_NAME%:/app/playwright-report ./playwright-report
                    docker cp %CONTAINER_NAME%:/app/test-results ./test-results
                    exit /b 0
                '''
            }
        }

        stage('Generate Allure Report') {
            steps {
                bat 'npm ci'
                bat 'npx allure generate allure-results --clean -o allure-report'
            }
        }
    }

    post {
        always {
            // Publish both reports as links on the build page
            publishHTML(target: [reportName: 'Allure Report', reportDir: 'allure-report',
                                 reportFiles: 'index.html', keepAll: true, alwaysLinkToLastBuild: true, allowMissing: true])
            publishHTML(target: [reportName: 'Playwright HTML Report', reportDir: 'playwright-report',
                                 reportFiles: 'index.html', keepAll: true, alwaysLinkToLastBuild: true, allowMissing: true])
            // Archive screenshots, videos and the execution log
            archiveArtifacts artifacts: 'test-results/**, test-execution-log.txt', allowEmptyArchive: true
            // Remove the finished container
            bat 'docker rm -f %CONTAINER_NAME% 2>nul || exit /b 0'
        }
    }
}
