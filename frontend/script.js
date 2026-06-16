// Use relative URLs for API calls - works both locally and on Vercel
// Locally: http://localhost:8000 -> http://localhost:8000/api/
// On Vercel: https://yourdomain.vercel.app -> https://yourdomain.vercel.app/api/
const API_BASE_URL = window.location.hostname === 'localhost' 
  ? 'http://localhost:8000' 
  : '/api';

const dropZone = document.getElementById('dropZone');
const fileInput = document.getElementById('fileInput');
const fileDetails = document.getElementById('fileDetails');
const uploadMessage = document.getElementById('uploadMessage');
const resetButton = document.getElementById('resetButton');
const questionInput = document.getElementById('questionInput');
const askButton = document.getElementById('askButton');
const loadingIndicator = document.getElementById('loadingIndicator');
const answerText = document.getElementById('answerText');
const citationList = document.getElementById('citationList');

let uploadedFileName = '';

function setLoading(isLoading) {
  loadingIndicator.classList.toggle('hidden', !isLoading);
  askButton.disabled = isLoading;
  questionInput.disabled = isLoading || !uploadedFileName;
}

function showMessage(text, type = 'info') {
  uploadMessage.textContent = text;
  uploadMessage.style.color = type === 'error' ? '#dc2626' : '#0f172a';
}

function updateUIAfterUpload(filename) {
  uploadedFileName = filename;
  fileDetails.innerHTML = `<strong>Loaded file:</strong> ${filename}`;
  fileDetails.classList.remove('hidden');
  resetButton.classList.remove('hidden');
  questionInput.disabled = false;
  askButton.disabled = false;
  showMessage('PDF uploaded successfully.', 'success');
}

function resetUI() {
  uploadedFileName = '';
  fileDetails.classList.add('hidden');
  resetButton.classList.add('hidden');
  questionInput.value = '';
  questionInput.disabled = true;
  askButton.disabled = true;
  answerText.textContent = 'Upload a PDF and ask a question to see the answer here.';
  citationList.innerHTML = '<p class="empty-text">Relevant chunks will appear here after a question.</p>';
  showMessage('', 'info');
}

async function uploadFile(file) {
  const formData = new FormData();
  formData.append('file', file);

  try {
    showMessage('Uploading PDF...', 'info');
    const uploadUrl = window.location.hostname === 'localhost' 
      ? `${API_BASE_URL}/upload`
      : `${API_BASE_URL}/upload`;
    const response = await fetch(uploadUrl, {
      method: 'POST',
      body: formData,
    });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || data.error || 'Upload failed.');
    }

    updateUIAfterUpload(data.filename);
  } catch (error) {
    showMessage(error.message, 'error');
  }
}

async function askQuestion() {
  const question = questionInput.value.trim();
  if (!question) {
    showMessage('Please enter a question.', 'error');
    return;
  }

  setLoading(true);
  answerText.textContent = '';
  citationList.innerHTML = '';
  showMessaskUrl = window.location.hostname === 'localhost'
      ? `${API_BASE_URL}/ask`
      : `${API_BASE_URL}/ask`;
    const response = await fetch(askUrl

  try {
    const response = await fetch(`${API_BASE_URL}/ask`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ question }),
    });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || data.error || 'Could not get an answer.');
    }

    answerText.textContent = data.answer;
    citationList.innerHTML = data.sources
      .map(
        (source) =>
          `<div class="citation-item"><p>${source.text}</p><div class="citation-score">Relevance score: ${source.score}</div></div>`
      )
      .join('');

    showMessage('Answer generated from PDF context.', 'success');
  } catch (error) {
    answerText.textContent = 'Unable to retrieve an answer right now.';
    citationList.innerHTML = '<p class="empty-text">No citations available.</p>';
    showMessage(error.message, 'error');
  } finally {
    setLoading(false);
  }
}

fileInput.addEventListener('change', () => {
  if (fileInput.files?.length) {
    uploadFile(fileInput.files[0]);
  }
});

dropZone.addEventListener('click', () => fileInput.click());

dropZone.addEventListener('dragover', (event) => {
  event.preventDefault();
  dropZone.classList.add('active');
});

dropZone.addEventListener('dragleave', () => dropZone.classList.remove('active'));

dropZone.addEventListener('drop', (event) => {
  event.preventDefault();
  dropZone.classList.remove('active');
  if (event.dataTransfer.files?.length) {
    uploadFile(event.dataTransfer.files[0]);
  }
});

askButton.addEventListener('click', askQuestion);
questionInput.addEventListener('keydown', (event) => {
  if (event.key === 'Enter' && !event.shiftKey) {
    event.preventDefault();
    const resetUrl = window.location.hostname === 'localhost'
      ? `${API_BASE_URL}/reset`
      : `${API_BASE_URL}/reset`;
    await fetch(resetUrl
  }
});

resetButton.addEventListener('click', async () => {
  try {
    await fetch(`${API_BASE_URL}/reset`, { method: 'POST' });
  } finally {
    resetUI();
  }
});

resetUI();
