document.addEventListener('DOMContentLoaded', () => {
  // --- Languages Database ---
  const languages = [
    { code: 'en', name: 'English', flag: '🇺🇸', speechCode: 'en-US' },
    { code: 'es', name: 'Spanish', flag: '🇪🇸', speechCode: 'es-ES' },
    { code: 'fr', name: 'French', flag: '🇫🇷', speechCode: 'fr-FR' },
    { code: 'de', name: 'German', flag: '🇩🇪', speechCode: 'de-DE' },
    { code: 'it', name: 'Italian', flag: '🇮🇹', speechCode: 'it-IT' },
    { code: 'pt', name: 'Portuguese', flag: '🇵🇹', speechCode: 'pt-PT' },
    { code: 'zh', name: 'Chinese', flag: '🇨🇳', speechCode: 'zh-CN' },
    { code: 'ja', name: 'Japanese', flag: '🇯🇵', speechCode: 'ja-JP' },
    { code: 'ko', name: 'Korean', flag: '🇰🇷', speechCode: 'ko-KR' },
    { code: 'hi', name: 'Hindi', flag: '🇮🇳', speechCode: 'hi-IN' },
    { code: 'ar', name: 'Arabic', flag: '🇸🇦', speechCode: 'ar-SA' },
    { code: 'ru', name: 'Russian', flag: '🇷🇺', speechCode: 'ru-RU' },
    { code: 'nl', name: 'Dutch', flag: '🇳🇱', speechCode: 'nl-NL' },
    { code: 'tr', name: 'Turkish', flag: '🇹🇷', speechCode: 'tr-TR' },
    { code: 'sv', name: 'Swedish', flag: '🇸🇪', speechCode: 'sv-SE' },
    { code: 'pl', name: 'Polish', flag: '🇵🇱', speechCode: 'pl-PL' },
    { code: 'vi', name: 'Vietnamese', flag: '🇻🇳', speechCode: 'vi-VN' },
    { code: 'id', name: 'Indonesian', flag: '🇮🇩', speechCode: 'id-ID' },
    { code: 'ur', name: 'Urdu', flag: '🇵🇰', speechCode: 'ur-PK' }
  ];

  // --- State Variables ---
  let selectedSourceLang = languages[0]; // Default: English
  let selectedTargetLang = languages[1]; // Default: Spanish
  let debounceTimeout = null;
  let recognition = null;
  let isRecording = false;

  // --- DOM Elements ---
  const sourceTextarea = document.getElementById('source-textarea');
  const targetTextarea = document.getElementById('target-textarea');
  const charCounter = document.getElementById('char-counter');
  const clearTextBtn = document.getElementById('clear-text-btn');
  const voiceInputBtn = document.getElementById('voice-input-btn');
  
  const swapLanguagesBtn = document.getElementById('swap-languages-btn');
  const translateBtn = document.getElementById('translate-btn');
  const autoTranslateToggle = document.getElementById('auto-translate-toggle');
  
  const speakBtn = document.getElementById('speak-btn');
  const copyBtn = document.getElementById('copy-btn');
  const translationLoader = document.getElementById('translation-loader');
  const statusBadge = document.getElementById('status-badge');
  
  const themeToggleBtn = document.getElementById('theme-toggle-btn');
  const historyToggleBtn = document.getElementById('history-toggle-btn');
  const historyBadge = document.getElementById('history-badge');
  const historyDrawer = document.getElementById('history-drawer');
  const drawerOverlay = document.getElementById('drawer-overlay');
  const closeDrawerBtn = document.getElementById('close-drawer-btn');
  const historyList = document.getElementById('history-list');
  const clearHistoryBtn = document.getElementById('clear-history-btn');
  const toastContainer = document.getElementById('toast-container');

  // Searchable Dropdowns Elements
  const sourceLangTrigger = document.getElementById('source-lang-trigger');
  const sourceLangDropdown = document.getElementById('source-lang-dropdown');
  const sourceLangSearch = document.getElementById('source-lang-search');
  const sourceOptionsList = document.getElementById('source-options-list');

  const targetLangTrigger = document.getElementById('target-lang-trigger');
  const targetLangDropdown = document.getElementById('target-lang-dropdown');
  const targetLangSearch = document.getElementById('target-lang-search');
  const targetOptionsList = document.getElementById('target-options-list');

  // --- Initialize Lucide Icons ---
  if (window.lucide) {
    window.lucide.createIcons();
  }

  // --- Theme Initializer ---
  const savedTheme = localStorage.getItem('theme') || 'dark';
  document.documentElement.setAttribute('data-theme', savedTheme);

  themeToggleBtn.addEventListener('click', () => {
    const currentTheme = document.documentElement.getAttribute('data-theme');
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', newTheme);
    localStorage.setItem('theme', newTheme);
    showToast(`Switched to ${newTheme === 'dark' ? 'Dark' : 'Light'} Mode`, 'info');
  });

  // --- Searchable Dropdown Setup ---
  function renderDropdownOptions(ulElement, searchInput, selectedLang, isSource) {
    const filter = searchInput.value.toLowerCase();
    ulElement.innerHTML = '';

    const filtered = languages.filter(lang => 
      lang.name.toLowerCase().includes(filter) || 
      lang.code.toLowerCase().includes(filter)
    );

    if (filtered.length === 0) {
      const li = document.createElement('li');
      li.textContent = 'No matching languages';
      li.style.cursor = 'default';
      li.style.color = 'var(--text-muted)';
      ulElement.appendChild(li);
      return;
    }

    filtered.forEach(lang => {
      const li = document.createElement('li');
      li.className = lang.code === selectedLang.code ? 'selected' : '';
      li.innerHTML = `<span class="selected-flag">${lang.flag}</span> <span>${lang.name}</span>`;
      
      li.addEventListener('click', () => {
        if (isSource) {
          selectedSourceLang = lang;
          updateDropdownTrigger(sourceLangTrigger, lang);
          sourceLangDropdown.parentElement.classList.remove('open');
          // If auto translate is active and text exists, trigger translation
          triggerImmediateOrDebouncedTranslation();
        } else {
          selectedTargetLang = lang;
          updateDropdownTrigger(targetLangTrigger, lang);
          targetLangDropdown.parentElement.classList.remove('open');
          triggerImmediateOrDebouncedTranslation();
        }
        renderDropdowns(); // Re-render lists to reflect new selection
      });

      ulElement.appendChild(li);
    });
  }

  function updateDropdownTrigger(triggerElement, lang) {
    triggerElement.querySelector('.selected-flag').textContent = lang.flag;
    triggerElement.querySelector('.selected-text').textContent = lang.name;
  }

  function renderDropdowns() {
    renderDropdownOptions(sourceOptionsList, sourceLangSearch, selectedSourceLang, true);
    renderDropdownOptions(targetOptionsList, targetLangSearch, selectedTargetLang, false);
  }

  // Event listeners for open/close dropdowns
  sourceLangTrigger.addEventListener('click', (e) => {
    e.stopPropagation();
    targetLangDropdown.parentElement.classList.remove('open');
    sourceLangDropdown.parentElement.classList.toggle('open');
    if (sourceLangDropdown.parentElement.classList.contains('open')) {
      sourceLangSearch.value = '';
      renderDropdowns();
      sourceLangSearch.focus();
    }
  });

  targetLangTrigger.addEventListener('click', (e) => {
    e.stopPropagation();
    sourceLangDropdown.parentElement.classList.remove('open');
    targetLangDropdown.parentElement.classList.toggle('open');
    if (targetLangDropdown.parentElement.classList.contains('open')) {
      targetLangSearch.value = '';
      renderDropdowns();
      targetLangSearch.focus();
    }
  });

  // Search input events
  sourceLangSearch.addEventListener('input', () => {
    renderDropdownOptions(sourceOptionsList, sourceLangSearch, selectedSourceLang, true);
  });

  targetLangSearch.addEventListener('input', () => {
    renderDropdownOptions(targetOptionsList, targetLangSearch, selectedTargetLang, false);
  });

  // Close dropdowns on clicking outside
  document.addEventListener('click', (e) => {
    if (!e.target.closest('.custom-select-container')) {
      sourceLangDropdown.parentElement.classList.remove('open');
      targetLangDropdown.parentElement.classList.remove('open');
    }
  });

  // --- Swap Languages ---
  swapLanguagesBtn.addEventListener('click', () => {
    // Prevent swap if recording
    if (isRecording) {
      stopVoiceRecording();
    }

    // Swap states
    const tempLang = selectedSourceLang;
    selectedSourceLang = selectedTargetLang;
    selectedTargetLang = tempLang;

    // Update triggers
    updateDropdownTrigger(sourceLangTrigger, selectedSourceLang);
    updateDropdownTrigger(targetLangTrigger, selectedTargetLang);

    // Swap text content
    const tempText = sourceTextarea.value;
    sourceTextarea.value = targetTextarea.value;
    targetTextarea.value = tempText;

    // Trigger update on heights/counters
    updateCharCounter();
    updateActionButtons();
    
    // Add swap rotation animation class
    const icon = swapLanguagesBtn.querySelector('i:visible') || swapLanguagesBtn.querySelector('i');
    if (icon) {
      icon.style.transition = 'transform 0.4s';
      icon.style.transform = icon.style.transform === 'rotate(180deg)' ? 'rotate(0deg)' : 'rotate(180deg)';
    }

    renderDropdowns();

    if (sourceTextarea.value.trim() !== '') {
      translateText();
    }
  });

  // --- Character Counter & Clear Button ---
  function updateCharCounter() {
    const length = sourceTextarea.value.length;
    charCounter.textContent = length;
    
    if (length >= 4800) {
      charCounter.classList.add('counter-warning');
    } else {
      charCounter.classList.remove('counter-warning');
    }

    // Show/hide clear button
    if (length > 0) {
      clearTextBtn.style.opacity = '1';
      clearTextBtn.style.visibility = 'visible';
    } else {
      clearTextBtn.style.opacity = '0';
      clearTextBtn.style.visibility = 'hidden';
    }
  }

  sourceTextarea.addEventListener('input', () => {
    updateCharCounter();
    if (sourceTextarea.value.trim() === '') {
      targetTextarea.value = '';
      updateActionButtons();
      statusBadge.classList.add('hidden');
    } else if (autoTranslateToggle.checked) {
      triggerDebouncedTranslation();
    }
  });

  clearTextBtn.addEventListener('click', () => {
    sourceTextarea.value = '';
    targetTextarea.value = '';
    updateCharCounter();
    updateActionButtons();
    statusBadge.classList.add('hidden');
    sourceTextarea.focus();
  });

  // --- Action Buttons States (Copy / Speech Output) ---
  function updateActionButtons() {
    const hasTranslation = targetTextarea.value.trim() !== '';
    copyBtn.disabled = !hasTranslation;
    speakBtn.disabled = !hasTranslation;
  }

  // --- Speech-to-Text (Voice Input) ---
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  
  if (SpeechRecognition) {
    recognition = new SpeechRecognition();
    recognition.continuous = false;
    recognition.interimResults = false;

    recognition.onstart = () => {
      isRecording = true;
      voiceInputBtn.classList.add('mic-recording');
      showToast('Listening... Speak now', 'info');
    };

    recognition.onresult = (event) => {
      const transcript = event.results[0][0].transcript;
      // Append text with spacing
      if (sourceTextarea.value.trim() !== '') {
        sourceTextarea.value += ' ' + transcript;
      } else {
        sourceTextarea.value = transcript;
      }
      
      updateCharCounter();
      sourceTextarea.dispatchEvent(new Event('input'));
    };

    recognition.onerror = (event) => {
      console.error('Speech recognition error:', event.error);
      stopVoiceRecording();
      if (event.error === 'not-allowed') {
        showToast('Microphone access denied. Please enable permission.', 'error');
      } else {
        showToast(`Speech Input error: ${event.error}`, 'error');
      }
    };

    recognition.onend = () => {
      stopVoiceRecording();
    };

    voiceInputBtn.addEventListener('click', () => {
      if (isRecording) {
        recognition.stop();
      } else {
        // Set speech detection language
        recognition.lang = selectedSourceLang.speechCode;
        recognition.start();
      }
    });
  } else {
    // Browser doesn't support Web Speech API
    voiceInputBtn.addEventListener('click', () => {
      showToast('Speech Recognition is not supported by your browser.', 'error');
    });
  }

  function stopVoiceRecording() {
    isRecording = false;
    voiceInputBtn.classList.remove('mic-recording');
  }

  // --- Text-to-Speech (Voice Output) ---
  speakBtn.addEventListener('click', () => {
    const text = targetTextarea.value.trim();
    if (!text) return;

    if ('speechSynthesis' in window) {
      // Cancel previous speech if speaking
      window.speechSynthesis.cancel();

      const utterance = new SpeechSynthesisUtterance(text);
      utterance.lang = selectedTargetLang.speechCode;

      // Try to load correct voice
      const voices = window.speechSynthesis.getVoices();
      const targetVoice = voices.find(v => v.lang === selectedTargetLang.speechCode || v.lang.startsWith(selectedTargetLang.code));
      if (targetVoice) {
        utterance.voice = targetVoice;
      }

      utterance.onstart = () => {
        speakBtn.classList.add('accent-color');
        showToast('Speaking translation...', 'info');
      };

      utterance.onend = () => {
        speakBtn.classList.remove('accent-color');
      };

      utterance.onerror = (e) => {
        console.error('Speech synthesis error:', e);
        speakBtn.classList.remove('accent-color');
        showToast('Failed to play text audio', 'error');
      };

      window.speechSynthesis.speak(utterance);
    } else {
      showToast('Text-to-Speech is not supported by your browser.', 'error');
    }
  });

  // Hotfix: Chrome requires fetching voices asynchronously
  if ('speechSynthesis' in window) {
    window.speechSynthesis.getVoices();
  }

  // --- Translation API Integration ---
  async function translateText() {
    const text = sourceTextarea.value.trim();
    if (text === '') {
      targetTextarea.value = '';
      updateActionButtons();
      statusBadge.classList.add('hidden');
      return;
    }

    const srcCode = selectedSourceLang.code;
    const tgtCode = selectedTargetLang.code;
    
    // Prevent redundant calls for exact same language
    if (srcCode === tgtCode) {
      targetTextarea.value = text;
      updateActionButtons();
      statusBadge.classList.remove('hidden');
      document.getElementById('status-badge-text').textContent = 'Identical languages';
      return;
    }

    translationLoader.classList.remove('hidden');
    statusBadge.classList.add('hidden');
    
    // Use Google Translate free API for better accuracy
    const url = `https://translate.googleapis.com/translate_a/single?client=gtx&sl=${srcCode}&tl=${tgtCode}&dt=t&q=${encodeURIComponent(text)}`;

    try {
      const response = await fetch(url);
      
      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      
      if (data && data[0]) {
        const translatedText = data[0].map(item => item[0]).join('');
        targetTextarea.value = translatedText;
        updateActionButtons();
        
        statusBadge.classList.remove('hidden');
        document.getElementById('status-badge-text').textContent = 'Translated';

        // Add to history
        addHistoryItem(text, translatedText, selectedSourceLang, selectedTargetLang);
      } else {
        showToast('Translation failed', 'error');
        targetTextarea.value = '';
        updateActionButtons();
      }
    } catch (error) {
      console.error('Translation error:', error);
      showToast('Connection error. Failed to reach translation server.', 'error');
      targetTextarea.value = '';
      updateActionButtons();
    } finally {
      translationLoader.classList.add('hidden');
    }
  }

  function triggerImmediateOrDebouncedTranslation() {
    if (sourceTextarea.value.trim() !== '') {
      if (debounceTimeout) clearTimeout(debounceTimeout);
      translateText();
    }
  }

  function triggerDebouncedTranslation() {
    if (debounceTimeout) clearTimeout(debounceTimeout);
    debounceTimeout = setTimeout(() => {
      translateText();
    }, 700); // 700ms debounce typing
  }

  translateBtn.addEventListener('click', () => {
    if (debounceTimeout) clearTimeout(debounceTimeout);
    translateText();
  });

  // --- Copy to Clipboard ---
  copyBtn.addEventListener('click', () => {
    const text = targetTextarea.value.trim();
    if (!text) return;

    navigator.clipboard.writeText(text)
      .then(() => {
        showToast('Translation copied to clipboard!', 'success');
      })
      .catch(err => {
        console.error('Failed to copy text:', err);
        showToast('Failed to copy text', 'error');
      });
  });

  // --- Custom Toasts ---
  function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    
    let iconName = 'info';
    if (type === 'success') iconName = 'check-circle-2';
    if (type === 'error') iconName = 'alert-circle';
    
    toast.innerHTML = `
      <i data-lucide="${iconName}" class="toast-icon"></i>
      <span>${message}</span>
    `;
    
    toastContainer.appendChild(toast);
    
    if (window.lucide) {
      window.lucide.createIcons({
        attrs: {
          class: 'toast-icon'
        }
      });
    }

    // Trigger transition
    setTimeout(() => {
      toast.classList.add('show');
    }, 10);

    // Remove toast after duration
    setTimeout(() => {
      toast.classList.remove('show');
      // Wait for slide-out transition before removing element
      setTimeout(() => {
        toast.remove();
      }, 400);
    }, 3200);
  }

  // --- Translation History Storage ---
  let translationHistory = [];

  function loadHistory() {
    const stored = localStorage.getItem('translationHistory');
    if (stored) {
      try {
        translationHistory = JSON.parse(stored);
      } catch (e) {
        console.error('Error parsing history:', e);
        translationHistory = [];
      }
    }
    updateHistoryUI();
  }

  function saveHistory() {
    localStorage.setItem('translationHistory', JSON.stringify(translationHistory));
    updateHistoryUI();
  }

  function addHistoryItem(srcText, tgtText, srcLang, tgtLang) {
    // Avoid saving short repetitive triggers, and prevent exact duplicates at the top
    if (srcText.length < 2) return;
    
    const duplicateIdx = translationHistory.findIndex(item => 
      item.srcText.toLowerCase() === srcText.toLowerCase() && 
      item.srcLang.code === srcLang.code && 
      item.tgtLang.code === tgtLang.code
    );

    if (duplicateIdx !== -1) {
      // Remove old duplicate to push to top
      translationHistory.splice(duplicateIdx, 1);
    }

    const newItem = {
      id: Date.now(),
      srcText,
      tgtText,
      srcLang: { code: srcLang.code, name: srcLang.name, flag: srcLang.flag, speechCode: srcLang.speechCode },
      tgtLang: { code: tgtLang.code, name: tgtLang.name, flag: tgtLang.flag, speechCode: tgtLang.speechCode },
      time: new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
    };

    // Add to top of list
    translationHistory.unshift(newItem);

    // Limit history length to 30 items
    if (translationHistory.length > 30) {
      translationHistory.pop();
    }

    saveHistory();
  }

  function deleteHistoryItem(id, event) {
    event.stopPropagation(); // Avoid triggering loading the item
    translationHistory = translationHistory.filter(item => item.id !== id);
    saveHistory();
    showToast('History item deleted', 'info');
  }

  function clearAllHistory() {
    if (translationHistory.length === 0) return;
    if (confirm('Are you sure you want to clear your translation history?')) {
      translationHistory = [];
      saveHistory();
      showToast('All translation history cleared', 'success');
    }
  }

  function updateHistoryUI() {
    // Badge counter
    historyBadge.textContent = translationHistory.length;
    
    if (translationHistory.length === 0) {
      historyList.innerHTML = `
        <div class="empty-history">
          <i data-lucide="history" class="empty-icon"></i>
          <p>Your translation history is empty</p>
          <p class="subtext">Translations will be automatically saved here</p>
        </div>
      `;
      if (window.lucide) window.lucide.createIcons();
      return;
    }

    historyList.innerHTML = '';
    translationHistory.forEach(item => {
      const div = document.createElement('div');
      div.className = 'history-item';
      div.innerHTML = `
        <div class="history-item-header">
          <span class="history-langpair">${item.srcLang.flag} ${item.srcLang.code} → ${item.tgtLang.flag} ${item.tgtLang.code}</span>
          <span class="history-time">${item.time}</span>
        </div>
        <div class="history-text">${escapeHtml(item.srcText)}</div>
        <div class="history-translated">${escapeHtml(item.tgtText)}</div>
        <button class="history-item-delete" title="Delete this translation">
          <i data-lucide="trash-2"></i>
        </button>
      `;

      // Load item back to translator on click
      div.addEventListener('click', () => {
        // Load languages
        const src = languages.find(l => l.code === item.srcLang.code);
        const tgt = languages.find(l => l.code === item.tgtLang.code);
        
        if (src) {
          selectedSourceLang = src;
          updateDropdownTrigger(sourceLangTrigger, src);
        }
        if (tgt) {
          selectedTargetLang = tgt;
          updateDropdownTrigger(targetLangTrigger, tgt);
        }
        
        // Load text
        sourceTextarea.value = item.srcText;
        targetTextarea.value = item.tgtText;
        
        updateCharCounter();
        updateActionButtons();
        renderDropdowns();
        
        statusBadge.classList.remove('hidden');
        document.getElementById('status-badge-text').textContent = 'Restored from history';
        
        // Close drawer
        closeHistoryDrawer();
        showToast('Restored translation from history', 'info');
      });

      // Delete handler
      div.querySelector('.history-item-delete').addEventListener('click', (e) => {
        deleteHistoryItem(item.id, e);
      });

      historyList.appendChild(div);
    });

    if (window.lucide) {
      window.lucide.createIcons();
    }
  }

  function escapeHtml(text) {
    const map = {
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, function(m) { return map[m]; });
  }

  // --- History Drawer Open/Close Logic ---
  function openHistoryDrawer() {
    historyDrawer.classList.add('open');
    document.body.style.overflow = 'hidden'; // Lock background scrolling
  }

  function closeHistoryDrawer() {
    historyDrawer.classList.remove('open');
    document.body.style.overflow = '';
  }

  historyToggleBtn.addEventListener('click', openHistoryDrawer);
  closeDrawerBtn.addEventListener('click', closeHistoryDrawer);
  drawerOverlay.addEventListener('click', closeHistoryDrawer);
  clearHistoryBtn.addEventListener('click', clearAllHistory);

  // --- Initial Setup Execution ---
  renderDropdowns();
  updateDropdownTrigger(sourceLangTrigger, selectedSourceLang);
  updateDropdownTrigger(targetLangTrigger, selectedTargetLang);
  updateCharCounter();
  updateActionButtons();
  loadHistory();
});
