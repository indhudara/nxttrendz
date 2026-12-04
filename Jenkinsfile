// Testing automatic deployment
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
        stage('Deploy') {
            steps {
                sshagent(['ec2-ssh-key']) {
                    sh '''
                        ssh -o StrictHostKeyChecking=no ubuntu@$EC2_HOST "
                            cd /home/ubuntu &&
                            sed -i 's/^IMAGE_TAG=.*/IMAGE_TAG=$BUILD_NUMBER/' .env &&
                            sudo docker compose pull &&
                            sudo docker compose up -d
                        "
                    '''
                }
            }
        }
    }
}
