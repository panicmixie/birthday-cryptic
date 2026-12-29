from http.server import BaseHTTPRequestHandler, HTTPServer


PAGE = r'''<!doctype html>
<html lang="en">
<head>
	<meta charset="utf-8">
	<meta name="viewport" content="width=device-width, initial-scale=1">
	<title>Birthday Cryptic</title>
	<style>
		:root {
			color-scheme: light;
			font-family: "Courier New", "Lucida Console", monospace;
			color: #30243b;
			background: #fff1d6;
		}
		* { box-sizing: border-box; }
		body {
			min-height: 100vh;
			margin: 0;
			padding: clamp(28px, 7vh, 72px) 20px 48px;
			background-color: #fff1d6;
			background-image:
				radial-gradient(circle, #f58cab 2px, transparent 2.5px),
				radial-gradient(circle, #63c6bd 2px, transparent 2.5px),
				radial-gradient(circle, #f6b94a 2px, transparent 2.5px);
			background-position: 0 0, 27px 31px, 54px 7px;
			background-size: 81px 81px;
		}
		main {
			width: min(100%, 650px);
			margin: 0 auto;
			display: flex;
			flex-direction: column;
			align-items: center;
			gap: clamp(24px, 5vh, 40px);
		}
		h1 {
			margin: 0;
			color: #30243b;
			font: 900 clamp(2.6rem, 9vw, 4.5rem)/1 "Courier New", monospace;
			letter-spacing: -.09em;
			text-shadow: 4px 4px 0 #f58cab;
		}
		h1 span { font-size: .65em; vertical-align: .12em; }
		.tagline {
			margin: -20px 0 0;
			padding: 7px 13px;
			border: 2px solid #30243b;
			border-radius: 999px;
			background: #ffd166;
			font-size: .78rem;
			font-weight: 900;
			letter-spacing: .12em;
			text-transform: uppercase;
		}
		.clue-card {
			width: 100%;
			padding: clamp(24px, 5vw, 40px);
			border: 3px dashed #30243b;
			border-radius: 12px;
			background: #fffdf6;
			box-shadow: 8px 8px 0 #f58cab;
		}
		.clue-label {
			margin: 0 0 14px;
			color: #c64f70;
			font-size: .75rem;
			font-weight: 900;
			letter-spacing: .14em;
			text-transform: uppercase;
		}
		.clue {
			margin: 0;
			font-size: clamp(1.35rem, 4.5vw, 2rem);
			font-weight: 700;
			line-height: 1.4;
		}
		.answer {
			display: flex;
			justify-content: center;
			max-width: 100%;
			overflow: hidden;
			border: 3px solid #30243b;
			border-radius: 8px;
			background: #fffdf6;
			box-shadow: 5px 5px 0 #63c6bd;
		}
		.letter {
			width: clamp(40px, 12vw, 66px);
			height: clamp(48px, 14vw, 72px);
			min-width: 0;
			padding: 0;
			border: 0;
			border-right: 3px solid #30243b;
			border-radius: 0;
			background: #fffdf6;
			color: #30243b;
			font: 900 clamp(1.5rem, 6vw, 2.25rem)/1 "Courier New", monospace;
			text-align: center;
			text-transform: uppercase;
			caret-color: transparent;
		}
		.letter:last-child { border-right: 0; }
		.letter:focus { outline: none; background: #c9f1e7; }
		.actions { display: flex; justify-content: center; gap: 20px; }
		.hint-options { display: flex; justify-content: center; flex-wrap: wrap; gap: 12px; }
		.hint-options[hidden] { display: none; }
		.hint-options button { min-width: 0; }
		button {
			min-width: 132px;
			padding: 13px 27px 15px;
			border: 3px solid #30243b;
			border-radius: 8px;
			color: #30243b;
			font: 900 1.05rem/1 "Courier New", monospace;
			text-transform: uppercase;
			box-shadow: 4px 4px 0 #30243b;
			cursor: pointer;
		}
		#hint {
			background: #f58cab;
		}
		#hint:active, #check:not(:disabled):active {
			transform: translate(3px, 3px);
			box-shadow: 1px 1px 0 #30243b;
		}
		#check {
			background: transparent;
			border-color: #8c8790;
			color: #8c8790;
			box-shadow: none;
		}
		#check:not(:disabled) {
			background: #ffd166;
			border-color: #30243b;
			color: #30243b;
			box-shadow: 4px 4px 0 #30243b;
		}
		#message {
			width: min(100%, 520px);
			min-height: 58px;
			margin: -18px 0 0;
			padding: 15px 20px;
			border: 3px dashed #30243b;
			border-radius: 8px;
			background: #fffdf6;
			box-shadow: 4px 4px 0 #63c6bd;
			font-size: 1rem;
			font-weight: 700;
			text-align: center;
		}
		#message:empty { display: none; }
		@media (max-width: 390px) {
			.actions { gap: 14px; }
			button { min-width: 0; padding-inline: 23px; }
		}
	</style>
</head>
<body>
<main>
	<h1>happy birthday <span aria-hidden="true">🎂</span></h1>
	<p class="tagline">a birthday cryptic</p>
	<section class="clue-card" aria-label="Today's cryptic clue">
		<p class="clue-label">birthday clue</p>
		<p class="clue">Early beer sounds like a messed up heart once a week? Cause for celebration!(8)</p>
	</section>
	<div class="answer" role="group" aria-label="Your answer">
		<input class="letter" aria-label="Letter 1" maxlength="1" autocomplete="off" autofocus>
		<input class="letter" aria-label="Letter 2" maxlength="1" autocomplete="off">
		<input class="letter" aria-label="Letter 3" maxlength="1" autocomplete="off">
		<input class="letter" aria-label="Letter 4" maxlength="1" autocomplete="off">
		<input class="letter" aria-label="Letter 5" maxlength="1" autocomplete="off">
		<input class="letter" aria-label="Letter 6" maxlength="1" autocomplete="off">
		<input class="letter" aria-label="Letter 7" maxlength="1" autocomplete="off">
		<input class="letter" aria-label="Letter 8" maxlength="1" autocomplete="off">
	</div>
	<div class="actions">
		<button id="hint" type="button">hints</button>
		<button id="check" type="button" disabled>check</button>
	</div>
	<div id="hint-options" class="hint-options" aria-label="Hint options" hidden>
		<button type="button" data-hint="indicators">indicators</button>
		<button type="button" data-hint="fodder">fodder</button>
		<button type="button" data-hint="definition">definition</button>

	</div>
	<p id="message" role="status" aria-live="polite"></p>
</main>
<script>
	const cells = [...document.querySelectorAll('.letter')];
	const message = document.getElementById('message');
	const check = document.getElementById('check');
	const hintOptions = document.getElementById('hint-options');
	const hintTexts = {
		indicators: 'Our indicator is “Early”, “sounds like”, and “messed up”. One of them is a selection indicator, which tells us to focus on a particular part of a fodder. The other is an anagram indicator - it tells us that the letters of the neighbouring fodder are to be rearranged. Our final indicator is a homophone indicator, telling us to sound out the neighbouring fodder.',
		fodder: 'Our fodder is “beer”, “heart”, and “once a week?”. We’ll use these words to form an answer as directed by the indicators.',
		definition: 'The definition here is “Cause for celebration!” and the answer will be something that is a cause for celebration',
	};

	function updateCheck() {
		check.disabled = !cells.every(cell => /^[A-Z]$/.test(cell.value));
	}

	cells.forEach((cell, index) => {
		cell.addEventListener('input', () => {
			cell.value = cell.value.replace(/[^a-z]/gi, '').slice(-1).toUpperCase();
			if (cell.value && index < cells.length - 1) cells[index + 1].focus();
			message.textContent = '';
			updateCheck();
		});
		cell.addEventListener('keydown', event => {
			if (cell.value && (event.key === 'Backspace' || event.key === 'Delete')) cell.select();
			if (event.key === 'Backspace' && !cell.value && index > 0) cells[index - 1].focus();
			if (event.key === 'ArrowLeft' && index > 0) cells[index - 1].focus();
			if (event.key === 'ArrowRight' && index < cells.length - 1) cells[index + 1].focus();
		});
		cell.addEventListener('paste', event => {
			const pasted = event.clipboardData.getData('text').toUpperCase().replace(/[^A-Z]/g, '');
			if (!pasted) return;
			event.preventDefault();
			pasted.slice(0, cells.length - index).split('').forEach((letter, offset) => {
				cells[index + offset].value = letter;
			});
			cells[Math.min(index + pasted.length, cells.length - 1)].focus();
			updateCheck();
		});
	});

	document.getElementById('hint').addEventListener('click', () => {
		hintOptions.hidden = !hintOptions.hidden;
	});

	hintOptions.addEventListener('click', event => {
		const option = event.target.closest('[data-hint]');
		if (option) message.textContent = hintTexts[option.dataset.hint];
	});

	check.addEventListener('click', () => {
		const answer = cells.map(cell => cell.value).join('');
		message.textContent = answer === 'BIRTHDAY' ? 'confetti.' : 'Gandalf softly whispered, "You shall not pass." ';
	});

	updateCheck();
</script>
</body>
</html>'''


class Handler(BaseHTTPRequestHandler):
	def do_GET(self):
		body = PAGE.encode('utf-8')
		self.send_response(200)
		self.send_header('Content-Type', 'text/html; charset=utf-8')
		self.send_header('Content-Length', str(len(body)))
		self.end_headers()
		self.wfile.write(body)


if __name__ == '__main__':
	print('Open http://localhost:8000 for the birthday cryptic.')
	HTTPServer(('127.0.0.1', 8000), Handler).serve_forever()
