# -*- coding: utf-8 -*-
with open(r'C:\Users\Admin\Documents\plane game\pixel_wings.py', 'r', encoding='utf-8') as f:
    code = f.read()

# 1) Add music generation to SoundGenerator
old_play = """    def play(self, name):
        if name in self.sounds:
            self.sounds[name].play()"""

new_play = """    def _make_music_track(self, notes, base_volume=0.12, wave_type='square', bpm=140):
        """Generate a looping music track from a list of (freq, beats) tuples"""
        beat_dur = 60.0 / bpm
        all_data = []
        for freq, beats in notes:
            dur = beat_dur * beats
            samples = int(self.sample_rate * dur)
            for i in range(samples):
                t = i / self.sample_rate
                env = min(1.0, i / (self.sample_rate * 0.01)) * max(0.0, 1.0 - (i - samples + self.sample_rate*0.02) / (self.sample_rate*0.02)) if samples > self.sample_rate*0.04 else 1.0
                if freq <= 0:
                    val = 0
                elif wave_type == 'square':
                    val = base_volume * env if math.sin(2 * math.pi * freq * t) >= 0 else -base_volume * env
                elif wave_type == 'saw':
                    val = base_volume * env * (2 * (t * freq % 1) - 1)
                elif wave_type == 'triangle':
                    val = base_volume * env * (2 * abs(2 * (t * freq % 1) - 1) - 1)
                else:
                    val = base_volume * env * math.sin(2 * math.pi * freq * t)
                all_data.append(int(max(-32767, min(32767, val * 32767))))
        buf = io.BytesIO()
        with wave.open(buf, 'wb') as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(self.sample_rate)
            wf.writeframes(struct.pack('<' + str(len(all_data)) + 'h', *all_data))
        buf.seek(0)
        return pygame.mixer.Sound(buf)

    def generate_music(self):
        try:
            # Chapter 1: Retro chiptune march - heroic & upbeat
            ch1_notes = [
                (392,1),(440,0.5),(494,0.5),(523,1),(494,0.5),(440,0.5),
                (392,1),(330,0.5),(349,0.5),(392,1.5),(0,0.5),
                (523,1),(494,0.5),(440,0.5),(392,1),(440,0.5),(494,0.5),
                (523,1),(587,0.5),(523,0.5),(494,1.5),(0,0.5),
                (330,1),(349,0.5),(392,0.5),(440,1),(392,0.5),(349,0.5),
                (330,1),(294,0.5),(330,0.5),(392,1.5),(0,0.5),
                (440,1),(494,0.5),(523,0.5),(587,1),(523,0.5),(494,0.5),
                (440,1),(392,0.5),(349,0.5),(392,1.5),(0,0.5),
            ]
            self.music_ch1 = self._make_music_track(ch1_notes, 0.10, 'square', 150)

            # Bass line for chapter 1
            ch1_bass = [
                (131,2),(165,2),(175,2),(131,2),
                (165,2),(196,2),(131,2),(165,2),
                (131,2),(175,2),(196,2),(165,2),
                (131,2),(165,2),(175,2),(131,2),
            ]
            self.music_ch1_bass = self._make_music_track(ch1_bass, 0.06, 'triangle', 150)

            # Chapter 2: Cyber synth - dark electronic
            ch2_notes = [
                (330,1),(0,0.5),(330,0.5),(415,1),(330,1),(0,0.5),(294,0.5),
                (330,1.5),(0,0.5),(415,1),(494,0.5),(466,0.5),
                (330,1),(0,0.5),(330,0.5),(523,1),(494,1),(0,0.5),(415,0.5),
                (440,1.5),(0,0.5),(370,1),(330,0.5),(294,0.5),
                (262,1),(0,0.5),(262,0.5),(330,1),(294,1),(0,0.5),(262,0.5),
                (247,1.5),(0,0.5),(294,1),(330,0.5),(370,0.5),
                (415,1),(0,0.5),(370,0.5),(330,1),(294,1),(0,0.5),(262,0.5),
                (330,1.5),(0,0.5),(294,1),(262,0.5),(247,0.5),
            ]
            self.music_ch2 = self._make_music_track(ch2_notes, 0.09, 'saw', 128)

            ch2_bass = [
                (82,2),(0,1),(82,1),(98,2),(0,1),(82,1),
                (110,2),(0,1),(98,1),(82,2),(0,1),(73,1),
                (82,2),(0,1),(82,1),(98,2),(0,1),(110,1),
                (82,2),(0,1),(73,1),(65,2),(0,1),(82,1),
            ]
            self.music_ch2_bass = self._make_music_track(ch2_bass, 0.07, 'triangle', 128)

            # Chapter 3: Bio horror - unsettling & organic
            ch3_notes = [
                (196,1.5),(0,0.5),(233,1),(196,1),(0,0.5),(175,0.5),
                (165,1.5),(0,0.5),(196,1),(233,0.5),(220,0.5),
                (196,1.5),(0,0.5),(165,1),(147,1),(0,0.5),(165,0.5),
                (175,1.5),(0,0.5),(196,1),(220,0.5),(196,0.5),
                (147,1.5),(0,0.5),(165,1),(175,1),(0,0.5),(196,0.5),
                (220,1.5),(0,0.5),(196,1),(175,0.5),(165,0.5),
                (147,1),(0,0.5),(131,0.5),(147,1),(165,1),(0,0.5),(175,0.5),
                (196,1.5),(0,1.5),
            ]
            self.music_ch3 = self._make_music_track(ch3_notes, 0.08, 'triangle', 100)

            ch3_bass = [
                (65,3),(0,1),(73,3),(0,1),
                (65,3),(0,1),(55,3),(0,1),
                (65,3),(0,1),(73,3),(0,1),
                (82,3),(0,1),(65,3),(0,1),
            ]
            self.music_ch3_bass = self._make_music_track(ch3_bass, 0.06, 'saw', 100)

            # Boss music: intense & dramatic
            boss_notes = [
                (196,0.5),(233,0.5),(262,0.5),(294,0.5),(330,0.5),(294,0.5),(262,0.5),(233,0.5),
                (196,0.5),(233,0.5),(262,0.5),(330,0.5),(370,0.5),(330,0.5),(262,0.5),(233,0.5),
                (175,0.5),(196,0.5),(233,0.5),(262,0.5),(294,0.5),(262,0.5),(233,0.5),(196,0.5),
                (165,0.5),(196,0.5),(233,0.5),(262,0.5),(294,1),(0,0.5),(330,0.5),
                (349,0.5),(330,0.5),(294,0.5),(262,0.5),(233,0.5),(262,0.5),(294,0.5),(330,0.5),
                (349,0.5),(392,0.5),(349,0.5),(330,0.5),(294,0.5),(262,0.5),(233,0.5),(196,0.5),
                (175,0.5),(196,0.5),(233,0.5),(262,0.5),(294,0.5),(330,0.5),(349,0.5),(392,0.5),
                (440,1),(392,0.5),(349,0.5),(330,1),(0,1),
            ]
            self.music_boss = self._make_music_track(boss_notes, 0.10, 'saw', 160)

            boss_bass = [
                (82,1),(98,1),(110,1),(82,1),
                (73,1),(82,1),(98,1),(110,1),
                (65,1),(73,1),(82,1),(98,1),
                (82,1),(98,1),(110,1),(131,1),
            ]
            self.music_boss_bass = self._make_music_track(boss_bass, 0.07, 'triangle', 160)

            self.music_channels = {'ch1': None, 'ch2': None, 'ch3': None, 'boss': None}
            self.current_music = None
        except Exception as e:
            self.music_ch1 = self.music_ch2 = self.music_ch3 = self.music_boss = None
            self.music_ch1_bass = self.music_ch2_bass = self.music_ch3_bass = self.music_boss_bass = None
            self.music_channels = {}; self.current_music = None

    def play_music(self, chapter, is_boss=False):
        try:
            if is_boss:
                if self.current_music == 'boss': return
                self._stop_music()
                if hasattr(self, 'music_boss') and self.music_boss:
                    ch1 = pygame.mixer.Channel(6); ch1.play(self.music_boss, loops=-1); ch1.set_volume(0.7)
                    ch2 = pygame.mixer.Channel(7); ch2.play(self.music_boss_bass, loops=-1); ch2.set_volume(0.5)
                    self.music_channels = {'boss_mel': ch1, 'boss_bass': ch2}
                    self.current_music = 'boss'
            else:
                key = f'ch{chapter}'
                if self.current_music == key: return
                self._stop_music()
                tracks = {1: (self.music_ch1, self.music_ch1_bass), 2: (self.music_ch2, self.music_ch2_bass), 3: (self.music_ch3, self.music_ch3_bass)}
                mel, bass = tracks.get(chapter, (self.music_ch1, self.music_ch1_bass))
                if mel:
                    ch1 = pygame.mixer.Channel(6); ch1.play(mel, loops=-1); ch1.set_volume(0.6)
                    ch2 = pygame.mixer.Channel(7); ch2.play(bass, loops=-1); ch2.set_volume(0.4)
                    self.music_channels = {'mel': ch1, 'bass': ch2}
                    self.current_music = key
        except: pass

    def _stop_music(self):
        try:
            for k, ch in self.music_channels.items():
                if ch: ch.stop()
            self.music_channels = {}; self.current_music = None
        except: pass

    def play(self, name):
        if name in self.sounds:
            self.sounds[name].play()"""

if old_play in code:
    code = code.replace(old_play, new_play)
    print("patched: music system")

# 2) Generate music after SoundGenerator init
old_gen = "        self._generate_all()"
new_gen = "        self._generate_all()\n        self.generate_music()"
if old_gen in code and 'generate_music' not in code:
    code = code.replace(old_gen, new_gen)
    print("patched: music generation call")

# 3) Add music control in game update - switch music by chapter
old_music_ctrl = "if self.state==Game.SPA and self.wave>50:"
new_music_ctrl = """# Background music control
        if self.state==Game.SPA and self.player and self.player.alive:
            chapter = 2 if self.wave > 100 else (2 if self.wave > 50 else 1)
            if self.wave > 100: chapter = 3
            is_boss = any(isinstance(e, Boss) and e.alive for e in self.enemies)
            try: self.sound.play_music(chapter, is_boss)
            except: pass
        elif self.state in (Game.SGO, Game.SVI):
            try: self.sound._stop_music()
            except: pass
        if self.state==Game.SPA and self.wave>50:"""
if old_music_ctrl in code and 'Background music control' not in code:
    code = code.replace(old_music_ctrl, new_music_ctrl)
    print("patched: music control")

# 4) Stop music on game over / victory
old_gameover = "self.game_over=True;self.state=Game.SGO"
if old_gameover in code:
    code = code.replace(old_gameover, "self.game_over=True;self.state=Game.SGO;self.sound._stop_music()")
    print("patched: stop music on game over")

with open(r'C:\Users\Admin\Documents\plane game\pixel_wings.py', 'w', encoding='utf-8') as f:
    f.write(code)
print("done")
