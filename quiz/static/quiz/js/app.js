class QuizApp {
    constructor() {
        this.questions = [];
        this.currentQuestionIndex = 0;
        this.score = 0;
        this.answers = [];
        this.selectedAnswer = null;
        this.init();
    }

    init() {
        this.setupEventListeners();
    }

    setupEventListeners() {
        document.getElementById('start-quiz').addEventListener('click', () => this.startQuiz());
        document.getElementById('check-btn').addEventListener('click', () => this.checkAnswer());
        document.getElementById('next-btn').addEventListener('click', () => this.nextQuestion());
        document.getElementById('restart-btn').addEventListener('click', () => this.restart());
        
        const allCheckbox = document.querySelector('input[value="전체"]');
        const otherCheckboxes = document.querySelectorAll('#sources-group input:not([value="전체"])');
        
        allCheckbox.addEventListener('change', (e) => {
            if (e.target.checked) {
                otherCheckboxes.forEach(cb => cb.checked = false);
            }
        });
        
        otherCheckboxes.forEach(cb => {
            cb.addEventListener('change', () => {
                if (Array.from(otherCheckboxes).some(c => c.checked)) {
                    allCheckbox.checked = false;
                }
            });
        });
    }

    async startQuiz() {
        const sources = this.getSelectedSources();
        const period = document.querySelector('input[name="period"]:checked').value;
        
        if (sources.length === 0) {
            alert('최소 하나의 언론사를 선택해주세요.');
            return;
        }
        
        this.showScreen('loading-screen');
        
        try {
            const response = await fetch('/api/quiz/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    sources: sources,
                    period: parseInt(period)
                })
            });
            
            const data = await response.json();
            
            if (data.success) {
                this.questions = data.questions;
                this.currentQuestionIndex = 0;
                this.score = 0;
                this.answers = [];
                this.selectedAnswer = null;
                this.showQuestion();
                this.showScreen('quiz-screen');
            } else {
                alert('퀴즈 생성 중 오류가 발생했습니다: ' + data.error);
                this.showScreen('setup-screen');
            }
        } catch (error) {
            alert('서버 연결 오류: ' + error.message);
            this.showScreen('setup-screen');
        }
    }

    getSelectedSources() {
        const checkboxes = document.querySelectorAll('#sources-group input:checked');
        return Array.from(checkboxes).map(cb => cb.value);
    }

    showScreen(screenId) {
        document.querySelectorAll('.screen').forEach(screen => {
            screen.classList.remove('active');
        });
        document.getElementById(screenId).classList.add('active');
    }

    showQuestion() {
        const question = this.questions[this.currentQuestionIndex];
        
        document.getElementById('question-number').textContent = `문제 ${this.currentQuestionIndex + 1}/${this.questions.length}`;
        document.getElementById('score').textContent = `점수: ${this.score}`;
        document.getElementById('question-text').textContent = question.question;
        
        const progressPercent = ((this.currentQuestionIndex + 1) / this.questions.length) * 100;
        document.getElementById('progress-fill').style.width = progressPercent + '%';
        
        const optionsContainer = document.getElementById('options-container');
        optionsContainer.innerHTML = '';
        
        // 해설 컨테이너 초기화 및 숨김
        const explanationContainer = document.getElementById('explanation-container');
        explanationContainer.innerHTML = '';
        explanationContainer.style.display = 'none';
        
        // 버튼 초기화
        document.getElementById('check-btn').style.display = 'none';
        document.getElementById('next-btn').style.display = 'none';
        
        // 선택된 답안 초기화
        this.selectedAnswer = null;
        
        question.options.forEach((option, index) => {
            const optionEl = document.createElement('div');
            optionEl.className = 'option';
            optionEl.textContent = option;
            optionEl.addEventListener('click', () => this.selectOption(index));
            optionsContainer.appendChild(optionEl);
        });
    }

    selectOption(index) {
        // 이미 정답을 확인한 경우 선택 불가
        if (document.getElementById('check-btn').style.display === 'none' && 
            document.getElementById('next-btn').style.display === 'block') {
            return;
        }
        
        // 모든 옵션의 선택 상태 초기화
        document.querySelectorAll('.option').forEach(option => {
            option.classList.remove('selected');
        });
        
        // 선택한 옵션 표시
        document.querySelectorAll('.option')[index].classList.add('selected');
        this.selectedAnswer = index;
        
        // 정답 확인 버튼 표시
        document.getElementById('check-btn').style.display = 'block';
    }

    checkAnswer() {
        if (this.selectedAnswer === null) {
            alert('답을 선택해주세요.');
            return;
        }
        
        const question = this.questions[this.currentQuestionIndex];
        const options = document.querySelectorAll('.option');
        
        // 모든 옵션 비활성화
        options.forEach((option, index) => {
            option.classList.add('disabled');
            option.style.pointerEvents = 'none';
            
            // 정답 표시
            if (index === question.correct_answer) {
                option.classList.add('correct');
            } 
            // 오답 표시 (선택한 답이 틀린 경우)
            else if (index === this.selectedAnswer && this.selectedAnswer !== question.correct_answer) {
                option.classList.add('incorrect');
            }
        });
        
        const isCorrect = this.selectedAnswer === question.correct_answer;
        if (isCorrect) {
            this.score += 10;
            document.getElementById('score').textContent = `점수: ${this.score}`;
        }
        
        // 답안 기록
        this.answers.push({
            question: question.question,
            userAnswer: question.options[this.selectedAnswer],
            correctAnswer: question.options[question.correct_answer],
            isCorrect: isCorrect,
            explanation: question.explanation
        });
        
        // 해설 표시
        if (question.explanation) {
            const explanationContainer = document.getElementById('explanation-container');
            explanationContainer.innerHTML = `
                <div class="explanation">
                    <strong>해설:</strong> ${question.explanation}
                </div>
            `;
            explanationContainer.style.display = 'block';
        }
        
        // 정답 확인 버튼 숨기고 다음 문제 버튼 표시
        document.getElementById('check-btn').style.display = 'none';
        document.getElementById('next-btn').style.display = 'block';
    }

    nextQuestion() {
        this.currentQuestionIndex++;
        
        if (this.currentQuestionIndex < this.questions.length) {
            this.showQuestion();
        } else {
            this.showResults();
        }
    }

    showResults() {
        this.showScreen('result-screen');
        
        document.getElementById('final-score').textContent = this.score;
        
        let message = '';
        if (this.score >= 90) {
            message = '완벽합니다! 시사상식이 매우 뛰어나시네요!';
        } else if (this.score >= 70) {
            message = '훌륭합니다! 좋은 결과입니다!';
        } else if (this.score >= 50) {
            message = '괜찮습니다! 조금 더 노력하면 좋겠네요.';
        } else {
            message = '더 많은 뉴스를 읽어보시는 것을 추천드립니다!';
        }
        
        document.getElementById('result-message').textContent = message;
        
        const reviewContainer = document.getElementById('answer-review');
        reviewContainer.innerHTML = '<h3>문제 리뷰</h3>';
        
        this.answers.forEach((answer, index) => {
            const reviewItem = document.createElement('div');
            reviewItem.className = 'review-item';
            
            const questionEl = document.createElement('div');
            questionEl.className = 'review-question';
            questionEl.textContent = `${index + 1}. ${answer.question}`;
            
            const answerEl = document.createElement('div');
            answerEl.className = `review-answer ${answer.isCorrect ? 'correct' : 'incorrect'}`;
            answerEl.innerHTML = `
                <div>당신의 답: ${answer.userAnswer} ${answer.isCorrect ? '✓' : '✗'}</div>
                ${!answer.isCorrect ? `<div>정답: ${answer.correctAnswer}</div>` : ''}
                ${answer.explanation ? `<div style="margin-top:5px; color:#666; font-size:0.9rem;">${answer.explanation}</div>` : ''}
            `;
            
            reviewItem.appendChild(questionEl);
            reviewItem.appendChild(answerEl);
            reviewContainer.appendChild(reviewItem);
        });
    }

    restart() {
        this.questions = [];
        this.currentQuestionIndex = 0;
        this.score = 0;
        this.answers = [];
        this.selectedAnswer = null;
        this.showScreen('setup-screen');
    }
}

document.addEventListener('DOMContentLoaded', () => {
    new QuizApp();
});