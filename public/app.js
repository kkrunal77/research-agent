document.addEventListener('DOMContentLoaded', () => {
    const queryInput = document.getElementById('queryInput');
    const submitBtn = document.getElementById('submitBtn');
    const loading = document.getElementById('loading');
    const logsContainer = document.getElementById('logsContainer');
    const answerSection = document.getElementById('answerSection');
    const finalAnswer = document.getElementById('finalAnswer');

    submitBtn.addEventListener('click', performResearch);
    queryInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            performResearch();
        }
    });

    async function performResearch() {
        const query = queryInput.value.trim();
        if (!query) return;

        // Reset UI
        submitBtn.disabled = true;
        queryInput.disabled = true;
        loading.classList.remove('hidden');
        logsContainer.innerHTML = '';
        answerSection.classList.add('hidden');
        finalAnswer.innerHTML = '';

        try {
            const response = await fetch('/agent', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ query })
            });

            const data = await response.json();
            
            if (data.error) {
                renderLog({ type: 'error', content: data.error });
            } else {
                renderLogsSequentially(data.logs, data.final_answer);
            }

        } catch (error) {
            renderLog({ type: 'error', content: error.message });
        } finally {
            submitBtn.disabled = false;
            queryInput.disabled = false;
            loading.classList.add('hidden');
        }
    }

    function renderLogsSequentially(logs, answer) {
        let i = 0;
        
        function next() {
            if (i < logs.length) {
                renderLog(logs[i]);
                i++;
                // Artificial delay to make it look like it's thinking in real time
                setTimeout(next, 600);
            } else {
                if (answer) {
                    answerSection.classList.remove('hidden');
                    finalAnswer.innerHTML = `<p>${answer}</p>`;
                }
            }
        }
        
        next();
    }

    function renderLog(log) {
        const div = document.createElement('div');
        
        if (log.type === 'tool_call') {
            div.className = 'log-item tool_call';
            div.innerHTML = `
                <div class="log-header">🧠 Thought</div>
                <div class="log-content" style="margin-bottom:10px;">${log.thought}</div>
                <div class="log-header">🔧 Tool Call</div>
                <div class="log-content"><strong>${log.tool_name}</strong>(${JSON.stringify(log.arguments)})</div>
            `;
        } else if (log.type === 'tool_result') {
            div.className = 'log-item tool_result';
            div.innerHTML = `
                <div class="log-header">📊 Tool Result</div>
                <div class="log-content">${log.result}</div>
            `;
        } else if (log.type === 'final') {
            div.className = 'log-item thought';
            div.innerHTML = `
                <div class="log-header">🧠 Final Thought</div>
                <div class="log-content">${log.thought}</div>
            `;
        } else if (log.type === 'error') {
            div.className = 'log-item';
            div.style.borderLeftColor = 'var(--warning)';
            div.innerHTML = `
                <div class="log-header">⚠️ Error</div>
                <div class="log-content">${log.content}</div>
            `;
        }

        logsContainer.appendChild(div);
        logsContainer.scrollTop = logsContainer.scrollHeight;
    }
});
