Problem: A newly diagnosed rural healthcare worker in Indiana needs to convert written patient care notes into spoken audio for patients with visual impairments or literacy challenges, but has no budget for proprietary TTS software, unreliable internet connectivity, and strict privacy regulations that prohibit sending patient text to cloud services — online TTS is unacceptable and professional tools cost $20-50/month.

Who: Beginner AI users, indie authors, healthcare workers on a budget, and hobbyists on Linux or Windows who need fully offline, privacy-friendly audio tools they can run on their own computers without technical expertise or recurring costs. Dylan Asdale (founder, Asdale Dynamics, LLC, formed Oct 2026, Indiana) requires publishable, sellable tools for his audience of AI beginners.

Today: They cope by (a) paying for cloud TTS/AI services (costly, requires internet, sends their text to third parties, privacy risk), or (b) stitching together fragmented forum posts and man pages that assume prior audio-engineering knowledge, which wastes hours and produces inconsistent results, or (c) going without, excluding patients/audiences from audio content.

Alternatives: 
1) eSpeak NG — free, offline, but produces robotic, low-fidelity speech; voice selection is limited; on Windows it requires building from source; no audio cleanup utilities included.
2) Amazon Polly — high-quality natural speech, but requires internet connection, costs per character, sends text to AWS (violates privacy for medical/sensitive content), and has no offline fallback.

Why this wins: A single, plain-English beginner manual with step-by-step install and usage commands for free offline TTS engines (Piper, eSpeak NG) and audio cleanup (Audacity) on both Linux and Windows, plus a static HTML site, fully automated offline tests, and zero cloud accounts or API keys required. Solves the concrete healthcare-worker problem above while remaining accessible to AI beginners. No proprietary dependencies.

VERDICT: BUILD