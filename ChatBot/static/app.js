// app.js

document.addEventListener('DOMContentLoaded', () => {
    // Initialise Lucide icons
    lucide.createIcons();

    // Elements
    const chatForm = document.getElementById('chat-form');
    const chatInput = document.getElementById('chat-input');
    const sendBtn = document.getElementById('send-btn');
    const messagesWrapper = document.getElementById('messages-wrapper');
    const typingIndicator = document.getElementById('typing-indicator');
    const scrollAnchor = document.getElementById('scroll-anchor');
    const heroBanner = document.getElementById('hero-banner');
    const suggestionPills = document.querySelectorAll('.suggestion-btn');

    const tplUserMsg = document.getElementById('tpl-user-msg');
    const tplBotMsg = document.getElementById('tpl-bot-msg');

    let isFirstMessage = true;
    
    // Configure marked for Markdown rendering
    marked.setOptions({
        breaks: true,
        gfm: true
    });

    // Event Listeners
    chatInput.addEventListener('input', () => {
        sendBtn.disabled = chatInput.value.trim() === '';
    });

    chatForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const query = chatInput.value.trim();
        if (!query) return;
        await handleQuery(query);
    });

    // Allow Enter to send, Shift+Enter for newline (though it's an input right now, good future proofing)
    chatInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            chatForm.dispatchEvent(new Event('submit'));
        }
    });

    suggestionPills.forEach(pill => {
        pill.addEventListener('click', async () => {
            const query = pill.getAttribute('data-query');
            if (query) {
                await handleQuery(query);
            }
        });
    });

    async function handleQuery(query) {
        if (isFirstMessage) {
            heroBanner.classList.add('opacity-0', '-translate-y-4', 'pointer-events-none', 'scale-95');
            setTimeout(() => { heroBanner.style.display = 'none'; }, 600);
            isFirstMessage = false;
        }

        addUserMessage(query);
        chatInput.value = '';
        sendBtn.disabled = true;
        chatInput.blur(); // Remove focus on mobile to hide keyboard

        showTyping();
        scrollToBottom();

        try {
            await new Promise(r => setTimeout(r, 700)); // Smooth UX delay
            const response = await fetch('/api/chat', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ query })
            });
            const result = await response.json();
            
            hideTyping();
            addBotMessage(result);
        } catch (error) {
            hideTyping();
            addBotMessage({
                is_confident: false,
                fallback_message: "Network error: Unable to connect to the AI model."
            });
        }
        scrollToBottom();
    }

    function addUserMessage(text) {
        const clone = tplUserMsg.content.cloneNode(true);
        const bubble = clone.querySelector('.bg-gradient-to-br');
        bubble.textContent = text;
        messagesWrapper.appendChild(clone);
    }

    function addBotMessage(result) {
        const clone = tplBotMsg.content.cloneNode(true);
        const contentContainer = clone.querySelector('.flex-1');
        
        let html = '';
        
        if (result.is_confident && result.best_faq) {
            const pct = result.confidence_pct;
            
            // Sleek minimalist progress line / pill badge
            let meterColor = pct >= 75 ? 'bg-emerald-500' : (pct >= 50 ? 'bg-amber-500' : 'bg-rose-500');
            let textColor = pct >= 75 ? 'text-emerald-400' : (pct >= 50 ? 'text-amber-400' : 'text-rose-400');
            
            html += `
                <div class="flex items-center gap-2 mb-3">
                    <div class="flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-zinc-900 border border-zinc-800">
                        <i data-lucide="target" class="w-3 h-3 ${textColor}"></i>
                        <span class="text-[10px] font-medium text-zinc-400 tracking-wide">${pct}% Match</span>
                    </div>
                    <div class="h-0.5 flex-1 max-w-[100px] bg-zinc-800 rounded-full overflow-hidden">
                        <div class="h-full ${meterColor} rounded-full" style="width: ${pct}%"></div>
                    </div>
                </div>
            `;
            
            // Question context
            html += `
                <div class="text-[13px] font-medium text-zinc-400 mb-2.5 flex items-start gap-1.5">
                    <i data-lucide="corner-down-right" class="w-3.5 h-3.5 mt-0.5 text-zinc-600"></i>
                    ${result.best_faq.question}
                </div>
            `;
            
            // Markdown Answer
            html += `
                <div class="markdown-body">
                    ${marked.parse(result.best_faq.answer)}
                </div>
            `;
            
        } else if (result.is_ai_generated) {
            // AI Generated Answer
            html += `
                <div class="flex items-center gap-2 mb-3">
                    <div class="flex items-center gap-1.5 px-2 py-0.5 rounded-full bg-violet-500/10 border border-violet-500/20">
                        <i data-lucide="sparkles" class="w-3 h-3 text-violet-400"></i>
                        <span class="text-[10px] font-medium text-violet-300 tracking-wide">Gemini AI</span>
                    </div>
                </div>
            `;
            
            html += `
                <div class="markdown-body">
                    ${marked.parse(result.ai_answer)}
                </div>
            `;
        } else {
            // Fallback UI
            html += `
                <div class="markdown-body mb-4">
                    <p>${result.fallback_message || "I couldn't find an exact match for that query."}</p>
                </div>
            `;
            
            if (result.suggestions && result.suggestions.length > 0) {
                html += `<div class="flex flex-col gap-2 border-l border-zinc-800 pl-4 mt-2">`;
                html += `<p class="text-[11px] text-zinc-500 uppercase tracking-wider font-semibold mb-1">Suggested Topics</p>`;
                
                result.suggestions.forEach(faq => {
                    html += `
                        <button class="text-left w-full px-3 py-2 bg-zinc-900/50 hover:bg-zinc-800 border border-zinc-800/50 hover:border-zinc-700 text-sm font-medium text-zinc-300 hover:text-zinc-100 rounded-lg transition-all duration-200 flex items-center gap-2 group" 
                            onclick="document.getElementById('chat-input').value = '${faq.question.replace(/'/g, "\\")}'; document.getElementById('send-btn').disabled = false;">
                            <i data-lucide="arrow-right" class="w-3.5 h-3.5 text-zinc-600 group-hover:text-violet-400 transition-colors"></i>
                            <span class="truncate">${faq.question}</span>
                        </button>
                    `;
                });
                html += `</div>`;
            }
        }
        
        contentContainer.innerHTML = html;
        messagesWrapper.appendChild(clone);
        
        // Re-initialise icons in the dynamically injected HTML
        lucide.createIcons();
    }

    function showTyping() {
        typingIndicator.classList.remove('hidden');
        setTimeout(() => typingIndicator.classList.remove('opacity-0'), 10);
    }

    function hideTyping() {
        typingIndicator.classList.add('opacity-0');
        setTimeout(() => typingIndicator.classList.add('hidden'), 300);
    }

    function scrollToBottom() {
        // Adjust for floating input bar
        const offset = 100;
        const bodyRect = document.body.getBoundingClientRect().top;
        const elementRect = scrollAnchor.getBoundingClientRect().top;
        const elementPosition = elementRect - bodyRect;
        const offsetPosition = elementPosition - offset;

        document.getElementById('chat-container').scrollTo({
             top: scrollAnchor.offsetTop,
             behavior: 'smooth'
        });
    }
});
