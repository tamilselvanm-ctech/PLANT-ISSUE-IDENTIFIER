/**
 * Plant Guard Pro - Application Logic & Interactive Diagnostic Engine
 * Supports Single-Surface, Dual-Surface (Upper + Underside), Camera Flip,
 * Native Mobile Camera Capture, and Automatic Foliar Stitching.
 */

document.addEventListener('DOMContentLoaded', () => {
    // --- DOM Elements ---
    const dropzone = document.getElementById('dropzone');
    const fileInput = document.getElementById('fileInput');
    const nativeCameraInput = document.getElementById('nativeCameraInput');
    const upperSideFileInput = document.getElementById('upperSideFileInput');
    const lowerSideFileInput = document.getElementById('lowerSideFileInput');
    const directCameraBtn = document.getElementById('directCameraBtn');

    const previewContainer = document.getElementById('previewContainer');
    const previewImage = document.getElementById('previewImage');
    const removeImageBtn = document.getElementById('removeImageBtn');
    const analyzeBtn = document.getElementById('analyzeBtn');
    const cropSelect = document.getElementById('cropSelect');
    const emptyState = document.getElementById('emptyState');
    const diagnosisContainer = document.getElementById('diagnosisContainer');

    // Main Card Mode Switcher Elements
    const mainSingleModeBtn = document.getElementById('mainSingleModeBtn');
    const mainBothSidesModeBtn = document.getElementById('mainBothSidesModeBtn');
    const singleInputSection = document.getElementById('singleInputSection');
    const bothSidesSection = document.getElementById('bothSidesSection');

    // Dual Input Slots on Main Card
    const btnSnapUpper = document.getElementById('btnSnapUpper');
    const btnUploadUpper = document.getElementById('btnUploadUpper');
    const btnSnapLower = document.getElementById('btnSnapLower');
    const btnUploadLower = document.getElementById('btnUploadLower');
    const thumbUpper = document.getElementById('thumbUpper');
    const thumbLower = document.getElementById('thumbLower');
    const boxUpper = document.getElementById('boxUpper');
    const boxLower = document.getElementById('boxLower');

    // Modal Live Stream Elements
    const cameraModal = document.getElementById('cameraModal');
    const openCameraBtn = document.getElementById('openCameraBtn');
    const closeCameraBtn = document.getElementById('closeCameraBtn');
    const captureBtn = document.getElementById('captureBtn');
    const video = document.getElementById('cameraVideo');
    const flipCameraBtn = document.getElementById('flipCameraBtn');
    const currentFacingText = document.getElementById('currentFacingText');
    const cameraDeviceSelect = document.getElementById('cameraDeviceSelect');
    const singleViewModeBtn = document.getElementById('singleViewModeBtn');
    const bothSidesModeBtn = document.getElementById('bothSidesModeBtn');
    const dualCaptureStrip = document.getElementById('dualCaptureStrip');
    const slotUpper = document.getElementById('slotUpper');
    const slotLower = document.getElementById('slotLower');
    const slotUpperImg = document.getElementById('slotUpperImg');
    const slotLowerImg = document.getElementById('slotLowerImg');
    const slotUpperPlaceholder = document.getElementById('slotUpperPlaceholder');
    const slotLowerPlaceholder = document.getElementById('slotLowerPlaceholder');
    const viewfinderInstruction = document.getElementById('viewfinderInstruction');
    const captureBtnText = document.getElementById('captureBtnText');
    const retakeDualBtn = document.getElementById('retakeDualBtn');
    const cameraErrorBox = document.getElementById('cameraErrorBox');
    const cameraFrameContainer = document.getElementById('cameraFrameContainer');
    const fallbackToDeviceCameraBtn = document.getElementById('fallbackToDeviceCameraBtn');

    // State Variables
    let currentFile = null;
    let cameraImageData = null;
    let cameraStream = null;
    let currentFacing = 'environment'; // 'environment' (back) or 'user' (front)
    let selectedDeviceId = null;
    let isBothSidesMode = false;
    let dualStep = 1;

    // Dual-surface images cache
    let upperSurfaceData = null;
    let lowerSurfaceData = null;

    // --- Main Card Mode Switching ---
    if (mainSingleModeBtn && mainBothSidesModeBtn) {
        mainSingleModeBtn.addEventListener('click', () => {
            mainSingleModeBtn.classList.add('active');
            mainBothSidesModeBtn.classList.remove('active');
            if (singleInputSection) singleInputSection.style.display = 'block';
            if (bothSidesSection) bothSidesSection.style.display = 'none';
        });

        mainBothSidesModeBtn.addEventListener('click', () => {
            mainBothSidesModeBtn.classList.add('active');
            mainSingleModeBtn.classList.remove('active');
            if (singleInputSection) singleInputSection.style.display = 'none';
            if (bothSidesSection) bothSidesSection.style.display = 'block';
        });
    }

    // --- Direct Native Camera Button ---
    if (directCameraBtn && nativeCameraInput) {
        directCameraBtn.addEventListener('click', () => {
            nativeCameraInput.click();
        });

        nativeCameraInput.addEventListener('change', (e) => {
            if (e.target.files && e.target.files[0]) {
                handleSelectedFile(e.target.files[0]);
            }
        });
    }

    // --- Dual Surface Capture on Main Card ---
    if (btnSnapUpper && upperSideFileInput) {
        btnSnapUpper.addEventListener('click', () => upperSideFileInput.click());
        btnUploadUpper.addEventListener('click', () => upperSideFileInput.click());

        upperSideFileInput.addEventListener('change', (e) => {
            if (e.target.files && e.target.files[0]) {
                const reader = new FileReader();
                reader.onload = (evt) => {
                    upperSurfaceData = evt.target.result;
                    if (thumbUpper) {
                        thumbUpper.src = upperSurfaceData;
                        thumbUpper.style.display = 'block';
                    }
                    if (boxUpper) {
                        const icon = boxUpper.querySelector('.dual-icon');
                        const p = boxUpper.querySelector('p');
                        if (icon) icon.style.display = 'none';
                        if (p) p.style.display = 'none';
                    }
                    checkAndCombineDualSurfaces();
                };
                reader.readAsDataURL(e.target.files[0]);
            }
        });
    }

    if (btnSnapLower && lowerSideFileInput) {
        btnSnapLower.addEventListener('click', () => lowerSideFileInput.click());
        btnUploadLower.addEventListener('click', () => lowerSideFileInput.click());

        lowerSideFileInput.addEventListener('change', (e) => {
            if (e.target.files && e.target.files[0]) {
                const reader = new FileReader();
                reader.onload = (evt) => {
                    lowerSurfaceData = evt.target.result;
                    if (thumbLower) {
                        thumbLower.src = lowerSurfaceData;
                        thumbLower.style.display = 'block';
                    }
                    if (boxLower) {
                        const icon = boxLower.querySelector('.dual-icon');
                        const p = boxLower.querySelector('p');
                        if (icon) icon.style.display = 'none';
                        if (p) p.style.display = 'none';
                    }
                    checkAndCombineDualSurfaces();
                };
                reader.readAsDataURL(e.target.files[0]);
            }
        });
    }

    function checkAndCombineDualSurfaces() {
        if (upperSurfaceData && lowerSurfaceData) {
            createDualSideComposite(upperSurfaceData, lowerSurfaceData, (compositeUrl) => {
                setAnalyzableImage(compositeUrl, "Dual-Surface Specimen (Upper & Underside Ready)");
            });
        } else if (upperSurfaceData) {
            setAnalyzableImage(upperSurfaceData, "Upper Surface Loaded (Add Underside if desired)");
        } else if (lowerSurfaceData) {
            setAnalyzableImage(lowerSurfaceData, "Underside Surface Loaded (Add Upper Side if desired)");
        }
    }

    // --- Single-Surface File Drag & Drop ---
    if (dropzone && fileInput) {
        dropzone.addEventListener('click', () => fileInput.click());

        ['dragenter', 'dragover'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                dropzone.classList.add('dragover');
            });
        });

        ['dragleave', 'drop'].forEach(eventName => {
            dropzone.addEventListener(eventName, (e) => {
                e.preventDefault();
                dropzone.classList.remove('dragover');
            });
        });

        dropzone.addEventListener('drop', (e) => {
            const files = e.dataTransfer.files;
            if (files && files[0]) handleSelectedFile(files[0]);
        });

        fileInput.addEventListener('change', (e) => {
            if (e.target.files && e.target.files[0]) handleSelectedFile(e.target.files[0]);
        });
    }

    function handleSelectedFile(file) {
        if (!file.type.match('image.*')) {
            alert('Please select a valid image file (JPG, PNG, WEBP).');
            return;
        }
        currentFile = file;
        cameraImageData = null;

        const reader = new FileReader();
        reader.onload = (e) => {
            setAnalyzableImage(e.target.result, "Specimen Ready");
        };
        reader.readAsDataURL(file);
    }

    if (removeImageBtn) {
        removeImageBtn.addEventListener('click', () => {
            currentFile = null;
            cameraImageData = null;
            upperSurfaceData = null;
            lowerSurfaceData = null;

            if (fileInput) fileInput.value = '';
            if (nativeCameraInput) nativeCameraInput.value = '';
            if (upperSideFileInput) upperSideFileInput.value = '';
            if (lowerSideFileInput) lowerSideFileInput.value = '';

            if (thumbUpper) thumbUpper.style.display = 'none';
            if (thumbLower) thumbLower.style.display = 'none';
            if (boxUpper) {
                const icon = boxUpper.querySelector('.dual-icon');
                const p = boxUpper.querySelector('p');
                if (icon) icon.style.display = 'block';
                if (p) p.style.display = 'block';
            }
            if (boxLower) {
                const icon = boxLower.querySelector('.dual-icon');
                const p = boxLower.querySelector('p');
                if (icon) icon.style.display = 'block';
                if (p) p.style.display = 'block';
            }

            if (previewContainer) previewContainer.style.display = 'none';
            if (mainBothSidesModeBtn && mainBothSidesModeBtn.classList.contains('active')) {
                if (bothSidesSection) bothSidesSection.style.display = 'block';
            } else {
                if (singleInputSection) singleInputSection.style.display = 'block';
            }
            if (analyzeBtn) analyzeBtn.disabled = true;
        });
    }

    function setAnalyzableImage(dataUrl, statusText = "Specimen Ready") {
        cameraImageData = dataUrl;
        currentFile = null;
        if (previewImage) previewImage.src = dataUrl;
        const statusLabel = document.getElementById('previewStatusLabel');
        if (statusLabel) statusLabel.innerText = statusText;

        if (singleInputSection) singleInputSection.style.display = 'none';
        if (bothSidesSection) bothSidesSection.style.display = 'none';
        if (previewContainer) previewContainer.style.display = 'block';
        if (analyzeBtn) analyzeBtn.disabled = false;
    }

    // --- Live Stream Camera Modal Controls ---
    if (openCameraBtn && cameraModal) {
        openCameraBtn.addEventListener('click', async () => {
            cameraModal.classList.add('open');
            hideCameraError();
            resetDualCapture();
            await enumerateVideoDevices();
            await startCameraStream();
        });

        closeCameraBtn.addEventListener('click', closeCamera);

        // Fallback button inside modal error box
        if (fallbackToDeviceCameraBtn && nativeCameraInput) {
            fallbackToDeviceCameraBtn.addEventListener('click', () => {
                closeCamera();
                nativeCameraInput.click();
            });
        }

        // View Mode Switch inside modal
        if (singleViewModeBtn && bothSidesModeBtn) {
            singleViewModeBtn.addEventListener('click', () => {
                isBothSidesMode = false;
                singleViewModeBtn.classList.add('active');
                bothSidesModeBtn.classList.remove('active');
                if (dualCaptureStrip) dualCaptureStrip.style.display = 'none';
                if (retakeDualBtn) retakeDualBtn.style.display = 'none';
                updateCaptureUIForSingle();
            });

            bothSidesModeBtn.addEventListener('click', () => {
                isBothSidesMode = true;
                bothSidesModeBtn.classList.add('active');
                singleViewModeBtn.classList.remove('active');
                if (dualCaptureStrip) dualCaptureStrip.style.display = 'grid';
                resetDualCapture();
            });
        }

        // Camera Flip (Front <-> Back)
        if (flipCameraBtn) {
            flipCameraBtn.addEventListener('click', async () => {
                currentFacing = (currentFacing === 'environment') ? 'user' : 'environment';
                if (currentFacingText) {
                    currentFacingText.innerText = currentFacing === 'environment' ? 'Back' : 'Front';
                }
                selectedDeviceId = null;
                await startCameraStream();
            });
        }

        // Device selector
        if (cameraDeviceSelect) {
            cameraDeviceSelect.addEventListener('change', async (e) => {
                selectedDeviceId = e.target.value;
                await startCameraStream();
            });
        }

        // Capture button
        if (captureBtn) {
            captureBtn.addEventListener('click', () => {
                if (!isBothSidesMode) {
                    const snapshot = grabCurrentFrame();
                    setAnalyzableImage(snapshot, "Photo Captured from Camera");
                    closeCamera();
                } else {
                    handleBothSidesCapture();
                }
            });
        }

        if (retakeDualBtn) {
            retakeDualBtn.addEventListener('click', resetDualCapture);
        }
    }

    async function enumerateVideoDevices() {
        if (!navigator.mediaDevices || !navigator.mediaDevices.enumerateDevices) return;
        try {
            const devices = await navigator.mediaDevices.enumerateDevices();
            const videoDevices = devices.filter(d => d.kind === 'videoinput');
            if (cameraDeviceSelect && videoDevices.length > 1) {
                cameraDeviceSelect.innerHTML = '';
                videoDevices.forEach((device, idx) => {
                    const opt = document.createElement('option');
                    opt.value = device.deviceId;
                    opt.text = device.label || `Camera ${idx + 1}`;
                    cameraDeviceSelect.appendChild(opt);
                });
                cameraDeviceSelect.style.display = 'inline-block';
            }
        } catch (e) {
            console.warn("Device enumeration notice:", e);
        }
    }

    async function startCameraStream() {
        if (cameraStream) {
            cameraStream.getTracks().forEach(track => track.stop());
            cameraStream = null;
        }

        hideCameraError();

        if (!navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) {
            showCameraError("Your browser or connection does not support direct live webcam streams. Use device camera capture instead.");
            return;
        }

        try {
            // Use ideal constraints to avoid OverconstrainedError on single-camera desktop devices
            const constraints = {
                video: selectedDeviceId 
                    ? { deviceId: { exact: selectedDeviceId }, width: { ideal: 1280 } }
                    : { facingMode: { ideal: currentFacing }, width: { ideal: 1280 } }
            };

            cameraStream = await navigator.mediaDevices.getUserMedia(constraints);
            video.srcObject = cameraStream;

            if (currentFacing === 'user') {
                video.classList.add('mirrored');
            } else {
                video.classList.remove('mirrored');
            }

            if (currentFacingText) {
                currentFacingText.innerText = currentFacing === 'environment' ? 'Back' : 'Front';
            }
        } catch (err) {
            console.warn("Specific constraints failed, trying basic video:", err);
            try {
                cameraStream = await navigator.mediaDevices.getUserMedia({ video: true });
                video.srcObject = cameraStream;
            } catch (fallbackErr) {
                console.error("Camera access failed completely:", fallbackErr);
                showCameraError(
                    fallbackErr.name === 'NotAllowedError' || fallbackErr.name === 'PermissionDismissedError'
                        ? "Webcam permission was blocked or dismissed. You can snap a photo directly using your device camera below!"
                        : "Webcam is currently in use by another app or unavailable. Please use the Device Camera button below."
                );
            }
        }
    }

    function showCameraError(msg) {
        if (cameraFrameContainer) cameraFrameContainer.style.display = 'none';
        if (cameraErrorBox) {
            cameraErrorBox.style.display = 'block';
            const errorMsgEl = document.getElementById('cameraErrorMsg');
            if (errorMsgEl) errorMsgEl.innerText = msg;
        }
        if (captureBtn) captureBtn.style.display = 'none';
    }

    function hideCameraError() {
        if (cameraFrameContainer) cameraFrameContainer.style.display = 'block';
        if (cameraErrorBox) cameraErrorBox.style.display = 'none';
        if (captureBtn) captureBtn.style.display = 'inline-flex';
    }

    function grabCurrentFrame() {
        const canvas = document.createElement('canvas');
        canvas.width = video.videoWidth || 640;
        canvas.height = video.videoHeight || 480;
        const ctx = canvas.getContext('2d');

        if (currentFacing === 'user') {
            ctx.translate(canvas.width, 0);
            ctx.scale(-1, 1);
        }
        ctx.drawImage(video, 0, 0, canvas.width, canvas.height);
        return canvas.toDataURL('image/jpeg', 0.92);
    }

    function handleBothSidesCapture() {
        if (dualStep === 1) {
            upperSurfaceData = grabCurrentFrame();
            if (slotUpperImg && slotUpperPlaceholder) {
                slotUpperImg.src = upperSurfaceData;
                slotUpperImg.style.display = 'block';
                slotUpperPlaceholder.style.display = 'none';
            }
            if (slotUpper) slotUpper.classList.remove('active');
            if (slotLower) slotLower.classList.add('active');

            dualStep = 2;
            if (captureBtnText) captureBtnText.innerText = 'Capture Underside (Bottom) (2/2)';
            if (viewfinderInstruction) viewfinderInstruction.innerText = 'Now flip leaf to capture UNDERSIDE';
            if (retakeDualBtn) retakeDualBtn.style.display = 'inline-block';

        } else if (dualStep === 2) {
            lowerSurfaceData = grabCurrentFrame();
            if (slotLowerImg && slotLowerPlaceholder) {
                slotLowerImg.src = lowerSurfaceData;
                slotLowerImg.style.display = 'block';
                slotLowerPlaceholder.style.display = 'none';
            }

            createDualSideComposite(upperSurfaceData, lowerSurfaceData, (compositeDataUrl) => {
                setAnalyzableImage(compositeDataUrl, "Dual-Surface Specimen (Upper & Underside Ready)");
                closeCamera();
            });
        }
    }

    function createDualSideComposite(imgAUrl, imgBUrl, callback) {
        const imgA = new Image();
        const imgB = new Image();
        let loaded = 0;

        function onLoad() {
            loaded++;
            if (loaded === 2) {
                const canvas = document.createElement('canvas');
                const targetW = 400;
                const targetH = 400;
                canvas.width = targetW * 2;
                canvas.height = targetH;
                const ctx = canvas.getContext('2d');

                // Draw Left: Upper surface
                ctx.drawImage(imgA, 0, 0, targetW, targetH);
                // Draw Right: Underside surface
                ctx.drawImage(imgB, targetW, 0, targetW, targetH);

                // Add informational labels
                ctx.fillStyle = 'rgba(0, 0, 0, 0.7)';
                ctx.fillRect(10, 10, 150, 30);
                ctx.fillRect(targetW + 10, 10, 175, 30);

                ctx.fillStyle = '#34d399';
                ctx.font = 'bold 14px sans-serif';
                ctx.fillText('🍃 Upper Surface', 20, 30);
                ctx.fillText('🔬 Underside (Abaxial)', targetW + 20, 30);

                // Dividing line
                ctx.strokeStyle = '#10b981';
                ctx.lineWidth = 3;
                ctx.beginPath();
                ctx.moveTo(targetW, 0);
                ctx.lineTo(targetW, targetH);
                ctx.stroke();

                callback(canvas.toDataURL('image/jpeg', 0.92));
            }
        }

        imgA.onload = onLoad;
        imgB.onload = onLoad;
        imgA.src = imgAUrl;
        imgB.src = imgBUrl;
    }

    function updateCaptureUIForSingle() {
        if (captureBtnText) captureBtnText.innerText = 'Capture Leaf';
        if (viewfinderInstruction) viewfinderInstruction.innerText = 'Center leaf within target';
    }

    function resetDualCapture() {
        dualStep = 1;
        upperSurfaceData = null;
        lowerSurfaceData = null;
        if (slotUpperImg) slotUpperImg.style.display = 'none';
        if (slotLowerImg) slotLowerImg.style.display = 'none';
        if (slotUpperPlaceholder) slotUpperPlaceholder.style.display = 'block';
        if (slotLowerPlaceholder) slotLowerPlaceholder.style.display = 'block';
        if (slotUpper) slotUpper.classList.add('active');
        if (slotLower) slotLower.classList.remove('active');
        if (retakeDualBtn) retakeDualBtn.style.display = 'none';

        if (isBothSidesMode) {
            if (captureBtnText) captureBtnText.innerText = 'Capture Upper Surface (Top) (1/2)';
            if (viewfinderInstruction) viewfinderInstruction.innerText = 'Position TOP side of leaf';
        } else {
            updateCaptureUIForSingle();
        }
    }

    function closeCamera() {
        if (cameraStream) {
            cameraStream.getTracks().forEach(track => track.stop());
            cameraStream = null;
        }
        cameraModal.classList.remove('open');
    }

    // --- Quick Demo Sample Click Handlers ---
    document.querySelectorAll('.sample-item').forEach(item => {
        item.addEventListener('click', () => {
            const sampleId = item.getAttribute('data-sample');
            runSampleDiagnosis(sampleId);
        });
    });

    async function runSampleDiagnosis(sampleId) {
        showLoadingState();
        try {
            const formData = new FormData();
            formData.append('sample_name', sampleId);
            formData.append('crop', cropSelect ? cropSelect.value : 'all');

            const response = await fetch('/predict', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            if (data.success) {
                setAnalyzableImage(data.image_url, `Sample Leaf (${sampleId})`);
                renderDiagnosisResult(data);
            } else {
                alert('Analysis failed: ' + (data.error || 'Unknown error'));
            }
        } catch (err) {
            console.error(err);
            alert('Connection error occurred while analyzing leaf specimen.');
        } finally {
            resetAnalyzeBtn();
        }
    }

    // --- Form Analysis Submission ---
    if (analyzeBtn) {
        analyzeBtn.addEventListener('click', async () => {
            if (!currentFile && !cameraImageData) {
                alert('Please upload a leaf photograph or snap a picture first.');
                return;
            }

            showLoadingState();
            const formData = new FormData();
            formData.append('crop', cropSelect ? cropSelect.value : 'all');

            if (currentFile) {
                formData.append('image', currentFile);
            } else if (cameraImageData) {
                formData.append('camera_image', cameraImageData);
            }

            try {
                const response = await fetch('/predict', {
                    method: 'POST',
                    body: formData
                });
                const data = await response.json();

                if (data.success) {
                    renderDiagnosisResult(data);
                } else {
                    alert('Diagnostic Error: ' + (data.error || 'Unable to process image'));
                }
            } catch (err) {
                console.error(err);
                alert('Connection error while contacting AI diagnosis engine.');
            } finally {
                resetAnalyzeBtn();
            }
        });
    }

    function showLoadingState() {
        if (analyzeBtn) {
            analyzeBtn.disabled = true;
            analyzeBtn.innerHTML = `<span class="spinner"></span> Analyzing Folium...`;
        }
    }

    function resetAnalyzeBtn() {
        if (analyzeBtn) {
            analyzeBtn.disabled = false;
            analyzeBtn.innerHTML = `<span>🚀</span> Run Full Diagnosis`;
        }
    }

    // --- Render Diagnosis Dashboard ---
    function renderDiagnosisResult(data) {
        if (emptyState) emptyState.style.display = 'none';
        if (diagnosisContainer) diagnosisContainer.style.display = 'block';

        // Badge Status
        const statusBadge = document.getElementById('diagStatusBadge');
        if (statusBadge) {
            statusBadge.className = `status-badge ${data.is_healthy ? 'healthy' : 'diseased'}`;
            statusBadge.innerHTML = data.is_healthy 
                ? `<span>✓</span> Foliage Normal` 
                : `<span>⚠️</span> Pathogen Detected`;
        }

        const urgencyBadge = document.getElementById('diagUrgencyBadge');
        if (urgencyBadge) {
            urgencyBadge.innerText = data.urgency;
        }

        // Titles
        const conditionTitle = document.getElementById('diagConditionTitle');
        if (conditionTitle) {
            conditionTitle.innerText = `${data.crop} - ${data.condition_name}`;
        }

        const pathogenLine = document.getElementById('diagPathogenLine');
        if (pathogenLine) {
            pathogenLine.innerHTML = `<strong>Pathogen:</strong> ${data.details.pathogen || 'N/A'} &nbsp;|&nbsp; <strong>Confidence:</strong> ${data.confidence}%`;
        }

        // Biometrics
        const m = data.metrics || {};
        document.getElementById('healthIndexVal').innerText = `${m.health_index || 85}/100`;
        document.getElementById('chlorosisVal').innerText = `${Math.round((m.chlorosis_ratio || 0) * 100)}%`;
        document.getElementById('necrosisVal').innerText = `${Math.round((m.necrosis_ratio || 0) * 100)}%`;

        // Summary
        const summaryText = document.getElementById('diagSummaryText');
        if (summaryText) {
            summaryText.innerText = data.details.summary || '';
        }

        // Treatment Tabs
        renderBulletList('listSymptoms', data.details.symptoms);
        renderBulletList('listOrganic', data.details.organic_treatment);
        renderBulletList('listChemical', data.details.chemical_treatment);
        renderBulletList('listPrevention', data.details.prevention);

        // Alternative Candidates
        const candidatesContainer = document.getElementById('candidatesList');
        if (candidatesContainer && data.top_candidates) {
            candidatesContainer.innerHTML = '';
            data.top_candidates.forEach(cand => {
                const item = document.createElement('div');
                item.className = 'candidate-bar-item';
                item.innerHTML = `
                    <div class="candidate-meta">
                        <span>${cand.crop} - ${cand.condition}</span>
                        <span>${cand.confidence}%</span>
                    </div>
                    <div class="candidate-track">
                        <div class="candidate-fill" style="width: ${cand.confidence}%;"></div>
                    </div>
                `;
                candidatesContainer.appendChild(item);
            });
        }

        // Prescription Report Link
        const reportBtn = document.getElementById('viewReportBtn');
        if (reportBtn && data.report_id) {
            reportBtn.href = `/report/${data.report_id}`;
            reportBtn.style.display = 'inline-flex';
        }

        // Smooth scroll to results on mobile devices
        if (window.innerWidth < 992) {
            diagnosisContainer.scrollIntoView({ behavior: 'smooth' });
        }
    }

    function renderBulletList(elementId, items) {
        const el = document.getElementById(elementId);
        if (!el) return;
        el.innerHTML = '';
        if (items && items.length > 0) {
            items.forEach(text => {
                const li = document.createElement('li');
                li.innerText = text;
                el.appendChild(li);
            });
        } else {
            const li = document.createElement('li');
            li.innerText = 'No specific intervention required.';
            el.appendChild(li);
        }
    }

    // --- Tab Switching ---
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            const targetTab = btn.getAttribute('data-tab');

            document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
            document.querySelectorAll('.tab-pane').forEach(p => p.classList.remove('active'));

            btn.classList.add('active');
            const activePane = document.getElementById(`tab-${targetTab}`);
            if (activePane) activePane.classList.add('active');
        });
    });

    // --- Catalog Filter & Live Search ---
    const catalogSearch = document.getElementById('catalogSearch');
    if (catalogSearch) {
        catalogSearch.addEventListener('input', (e) => {
            const query = e.target.value.toLowerCase().trim();
            document.querySelectorAll('.disease-card').forEach(card => {
                const text = card.innerText.toLowerCase();
                card.style.display = text.includes(query) ? 'flex' : 'none';
            });
        });
    }

    document.querySelectorAll('.pill-btn').forEach(btn => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('.pill-btn').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            const crop = btn.getAttribute('data-crop').toLowerCase();

            document.querySelectorAll('.disease-card').forEach(card => {
                const cardCrop = card.getAttribute('data-crop').toLowerCase();
                if (crop === 'all' || cardCrop === crop) {
                    card.style.display = 'flex';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    });
});
