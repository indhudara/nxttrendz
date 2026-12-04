pipeline {
    agent any

    environment {
        DOCKER_ID = 'indhudara'
        BACKEND = "${DOCKER_ID}/nxttrendz-backend"
        FRONTEND = "${DOCKER_ID}/nxttrendz-frontend"
        EC2_HOST = '172.31.33.124'
    }

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/indhudara/nxttrendz.git'
            }
        }

        stage('Build') {
            steps {
                sh 'docker build -t $BACKEND:v$BUILD_NUMBER ./backend'
                sh 'docker build -t $FRONTEND:v$BUILD_NUMBER ./frontend'
            }
        }

        stage('Push') {
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'dockerhub-credentials',
                    usernameVariable: 'DOCKER_USER',
                    passwordVariable: 'DOCKER_PASS'
                )]) {
                    sh 'echo $DOCKER_PASS | docker login -u $DOCKER_USER --password-stdin'
                    sh 'docker push $BACKEND:v$BUILD_NUMBER'
                    sh 'docker push $FRONTEND:v$BUILD_NUMBER'
                }
            }
        }
    }
}
