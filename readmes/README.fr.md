# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Skill non officiel pour Claude Code et Codex qui clone des voix et lit dialogues ou narrations hors ligne avec CosyVoice 3 d'Alibaba.

## Articles liés

- Test du modèle: [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning)
- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)
- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)

## Dépôts liés

| Dépôt | Modèle | Article de test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

## Fonctionnalités

- Clone une voix à partir d'un enregistrement et peut suivre des consignes de dialecte chinois.
- Traite les lots avec un seul chargement du modèle et enregistre le seed de chaque prise. `--n` vaut 1 par défaut et accepte jusqu'à 10.
- Normalise le texte chinois et prend en charge les phonèmes CMU pour les mots anglais dans les phrases chinoises.
- Vérifie les prises par rapport au script avec Whisper si vous passez `--verify`.

## Installation

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

Ou dites-le simplement à votre agent :
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

Pour un seul projet, clonez dans `.claude/skills/cosyvoice3-tts` (Claude Code) ou `.agents/skills/cosyvoice3-tts` (Codex) à l'intérieur du projet. Redémarrez l'agent si le skill n'apparaît pas.

L'installation nécessite Linux x86-64 ou macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip` et `ffmpeg`.

## Utilisation

Lancez d'abord `doctor`, relisez le plan de `setup`, puis approuvez l'installation. Préparez un enregistrement utilisable et sa transcription.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (tapez `$` au lieu de `/`, ou choisissez le skill avec `/skills`) :
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### Ou dites-le simplement

```
Clone ma voix à partir de me.wav et lis « Bienvenue sur la base lunaire » avec CosyVoice
Lis cette réplique en cantonais avec ma voix, un peu plus lentement
Double chaque réplique de lines.json avec ma voix, 3 versions chacune, en ogg pour Godot
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Vérifie le matériel, le disque, les outils et les composants installés. |
| `setup` | Affiche le plan ou installe avec `--yes`. |
| `clone` | Synthétise la parole à partir d'une référence. |
| `transcribe` | Rédige un brouillon de transcription de référence avec Whisper. |
| `codex-rule` | Affiche une règle propre au script pour l'accès au GPU Intel. |

### Sortie

`./cosyvoice3-tts-output/<time>-<name>/` contient par défaut `<id>-seed<seed>.wav` et `.mp3` (OGG en option), les WAV originaux dans `raw/`, le détail des prises dans `manifest.json` et un `index.html` jouable. Le post-traitement coupe les silences, applique un fondu de sortie de 30 ms et normalise à -16 LUFS à la fréquence d'échantillonnage du modèle.

## Matériel

CPU, GPU Intel (PyTorch XPU) ou GPU NVIDIA (CUDA). Sur macOS (Apple Silicon ou Intel), le CPU est utilisé. Voir [matériel](../references/hardware.md) pour le choix du périphérique, les durées et l'espace disque.

Pour l'accès au GPU Intel depuis Codex, voir [dépannage du sandbox](../references/troubleshooting.md#gpu_not_visible-inside-an-agent). Affichez la règle pour une installation au niveau utilisateur avec cette commande.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## Limites

- Générer de la parole sans référence. CosyVoice 3 n'a pas de voix intégrée.
- Lire de façon fiable des phrases pleines de termes anglais ou produire du japonais. Voir [précision mesurée](../references/accuracy.md).
- Parler hokkien ou exprimer une émotion forte par la seule consigne. Voir [dialectes](../references/dialects.md).

## Licence

Ce skill est sous [MIT](../LICENSE). Le modèle et le code sont sous Apache-2.0 et autorisent l'usage commercial. Utilisez une référence que vous avez le droit de cloner. Voir [licences et liens amont](../references/license.md).

## Du même auteur

[Articles sur les outils d'IA pour le développement de jeux](https://terryl.in/fr/blog).
