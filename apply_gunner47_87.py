#!/usr/bin/env python3
"""
Patches GerqD/gyver_lamp with all 87 exact effects (0..86) from
nikitakiselev/gunner47_v2 (firmware/gunner47_v2.87in1/Constants.h).

Usage:
  1. Upload this file to the root of your fork (GerqD/gyver_lamp).
  2. Run the GitHub Actions workflow "Build Android APK" — it executes
     this script automatically before building the APK.
"""
from pathlib import Path

FILES = {
    "packages/control_repository/lib/src/models/mode.dart": r'''/// Lamp modes matching nikitakiselev/gunner47_v2 (87 effects, indices 0..86).
enum GyverLampMode {
  /// #0 White Light
  whiteColor,
  /// #1 Color
  color,
  /// #2 Color Shift
  colors,
  /// #3 Madness
  madness,
  /// #4 Clouds
  clouds,
  /// #5 Lava
  lava,
  /// #6 Plasma
  plasma,
  /// #7 Rainbow 3D
  rainbow,
  /// #8 Peacock
  rainbowStripes,
  /// #9 Zebra
  zebra,
  /// #10 Forest
  forest,
  /// #11 Ocean
  ocean,
  /// #12 Bouncing Balls
  bballs,
  /// #13 Borderless Balls
  ballsBounce,
  /// #14 Popcorn
  popcorn,
  /// #15 Spirograph
  spiro,
  /// #16 Prismata
  prismata,
  /// #17 Smoke Balls
  smokeballs,
  /// #18 Flame
  flame,
  /// #19 Fire 2021
  fire2021,
  /// #20 Pacific
  pacific,
  /// #21 Shadows
  shadows,
  /// #22 DNA
  dna,
  /// #23 Flock
  flock,
  /// #24 Flock & Predator
  flockNPr,
  /// #25 Butterflies
  butterflys,
  /// #26 Butterfly Lamp
  butterflysLamp,
  /// #27 Snakes
  snakes,
  /// #28 Nexus
  nexus,
  /// #29 Spheres
  spheres,
  /// #30 Sinusoid
  sinusoid3,
  /// #31 Metaballs
  metaballs,
  /// #32 Aurora
  aurora,
  /// #33 Plasma Lamp
  spider,
  /// #34 Lava Lamp
  lavalamp,
  /// #35 Liquid Lamp
  liquidlamp,
  /// #36 Liquid Lamp Auto
  liquidlampAuto,
  /// #37 Glass Drops
  drops,
  /// #38 Matrix
  matrix,
  /// #39 Fire 2012
  fire2012,
  /// #40 Fire 2018
  fire2018,
  /// #41 Fire 2020
  fire2020,
  /// #42 Fire
  fire,
  /// #43 Flame Whirl
  whirl,
  /// #44 Color Whirl
  whirlMulti,
  /// #45 Magma
  magma,
  /// #46 Boiling
  lland,
  /// #47 Waterfall
  waterfall,
  /// #48 Waterfall 4-in-1
  waterfall4in1,
  /// #49 Pool
  pool,
  /// #50 Pulse
  pulse,
  /// #51 Rainbow Pulse
  pulseRainbow,
  /// #52 White Pulse
  pulseWhite,
  /// #53 Oscillator
  oscillating,
  /// #54 Fountain
  fountain,
  /// #55 Fairy
  fairy,
  /// #56 Comet
  comet,
  /// #57 Color Comet
  cometColor,
  /// #58 Two Comets
  cometTwo,
  /// #59 Three Comets
  cometThree,
  /// #60 Attract
  attract,
  /// #61 Floating Fire
  firefly,
  /// #62 Top Fire
  fireflyTop,
  /// #63 Rainbow Snake
  snake,
  /// #64 Confetti
  sparkles,
  /// #65 Twinkles
  twinkles,
  /// #66 Smoke
  smoke,
  /// #67 Color Smoke
  smokeColor,
  /// #68 Picasso
  picasso,
  /// #69 Waves
  waves,
  /// #70 Colored Dragee
  sand,
  /// #71 Combination Lock
  rings,
  /// #72 Rubik Cube
  cube2d,
  /// #73 Cloud in a Jar
  simpleRain,
  /// #74 Storm in a Jar
  stormyRain,
  /// #75 Precipitation
  colorRain,
  /// #76 Color Rain
  rain,
  /// #77 Snowfall
  snow,
  /// #78 Starfall
  starfall,
  /// #79 Leapers
  leapers,
  /// #80 Fireflies
  fireflies,
  /// #81 Firefly Trails
  lighterTraces,
  /// #82 Lumenjer
  lumenjer,
  /// #83 Paintball
  paintball,
  /// #84 Rainbow
  verticalRainbow,
  /// #85 Clock
  clock,
  /// #86 Scrolling Text
  text,
  ;

  /// Returns [GyverLampMode] for the given [index], clamped to valid range.
  static GyverLampMode fromIndex(int index) {
    final safeIndex = index.clamp(0, GyverLampMode.values.length - 1);
    return GyverLampMode.values[safeIndex];
  }
}
''',

    "packages/gyver_lamp_effects/lib/src/models/gyver_lamp_effect_type.dart": r'''/// Effect types matching nikitakiselev/gunner47_v2 (87 effects, indices 0..86).
enum GyverLampEffectType {
  /// #0 White Light
  whiteColor,
  /// #1 Color
  color,
  /// #2 Color Shift
  colors,
  /// #3 Madness
  madness,
  /// #4 Clouds
  clouds,
  /// #5 Lava
  lava,
  /// #6 Plasma
  plasma,
  /// #7 Rainbow 3D
  rainbow,
  /// #8 Peacock
  rainbowStripes,
  /// #9 Zebra
  zebra,
  /// #10 Forest
  forest,
  /// #11 Ocean
  ocean,
  /// #12 Bouncing Balls
  bballs,
  /// #13 Borderless Balls
  ballsBounce,
  /// #14 Popcorn
  popcorn,
  /// #15 Spirograph
  spiro,
  /// #16 Prismata
  prismata,
  /// #17 Smoke Balls
  smokeballs,
  /// #18 Flame
  flame,
  /// #19 Fire 2021
  fire2021,
  /// #20 Pacific
  pacific,
  /// #21 Shadows
  shadows,
  /// #22 DNA
  dna,
  /// #23 Flock
  flock,
  /// #24 Flock & Predator
  flockNPr,
  /// #25 Butterflies
  butterflys,
  /// #26 Butterfly Lamp
  butterflysLamp,
  /// #27 Snakes
  snakes,
  /// #28 Nexus
  nexus,
  /// #29 Spheres
  spheres,
  /// #30 Sinusoid
  sinusoid3,
  /// #31 Metaballs
  metaballs,
  /// #32 Aurora
  aurora,
  /// #33 Plasma Lamp
  spider,
  /// #34 Lava Lamp
  lavalamp,
  /// #35 Liquid Lamp
  liquidlamp,
  /// #36 Liquid Lamp Auto
  liquidlampAuto,
  /// #37 Glass Drops
  drops,
  /// #38 Matrix
  matrix,
  /// #39 Fire 2012
  fire2012,
  /// #40 Fire 2018
  fire2018,
  /// #41 Fire 2020
  fire2020,
  /// #42 Fire
  fire,
  /// #43 Flame Whirl
  whirl,
  /// #44 Color Whirl
  whirlMulti,
  /// #45 Magma
  magma,
  /// #46 Boiling
  lland,
  /// #47 Waterfall
  waterfall,
  /// #48 Waterfall 4-in-1
  waterfall4in1,
  /// #49 Pool
  pool,
  /// #50 Pulse
  pulse,
  /// #51 Rainbow Pulse
  pulseRainbow,
  /// #52 White Pulse
  pulseWhite,
  /// #53 Oscillator
  oscillating,
  /// #54 Fountain
  fountain,
  /// #55 Fairy
  fairy,
  /// #56 Comet
  comet,
  /// #57 Color Comet
  cometColor,
  /// #58 Two Comets
  cometTwo,
  /// #59 Three Comets
  cometThree,
  /// #60 Attract
  attract,
  /// #61 Floating Fire
  firefly,
  /// #62 Top Fire
  fireflyTop,
  /// #63 Rainbow Snake
  snake,
  /// #64 Confetti
  sparkles,
  /// #65 Twinkles
  twinkles,
  /// #66 Smoke
  smoke,
  /// #67 Color Smoke
  smokeColor,
  /// #68 Picasso
  picasso,
  /// #69 Waves
  waves,
  /// #70 Colored Dragee
  sand,
  /// #71 Combination Lock
  rings,
  /// #72 Rubik Cube
  cube2d,
  /// #73 Cloud in a Jar
  simpleRain,
  /// #74 Storm in a Jar
  stormyRain,
  /// #75 Precipitation
  colorRain,
  /// #76 Color Rain
  rain,
  /// #77 Snowfall
  snow,
  /// #78 Starfall
  starfall,
  /// #79 Leapers
  leapers,
  /// #80 Fireflies
  fireflies,
  /// #81 Firefly Trails
  lighterTraces,
  /// #82 Lumenjer
  lumenjer,
  /// #83 Paintball
  paintball,
  /// #84 Rainbow
  verticalRainbow,
  /// #85 Clock
  clock,
  /// #86 Scrolling Text
  text,
}
''',

    "packages/gyver_lamp_effects/lib/src/generators/gunner47_frames_generator.dart": r'''import 'dart:math' as math;
import 'package:flutter/material.dart';
import 'package:gyver_lamp_effects/src/generators/generators.dart';
import 'package:gyver_lamp_effects/src/models/models.dart';

/// Procedural 16x16 preview generator covering the 70 extra effects from
/// nikitakiselev/gunner47_v2.87in1.
final class Gunner47FramesGenerator extends FramesGenerator {
  Gunner47FramesGenerator({
    required super.dimension,
    required this.kind,
  }) : super(blur: kind == 'clock' || kind == 'text' || kind == 'cube' ? 0.5 : 3.0);

  final String kind;
  double _t = 0;

  @override
  Frame generate({
    required int speed,
    required int scale,
  }) {
    final dt = 0.025 + (speed / 255.0) * 0.14;
    _t += dt;
    final n = dimension;
    final sNorm = scale / 255.0;
    final data = List<Color>.filled(n * n, Colors.black);

    for (var y = 0; y < n; y++) {
      for (var x = 0; x < n; x++) {
        data[y * n + x] = _pixel(x, y, n, _t, sNorm);
      }
    }
    return Frame(dimension: n, data: data);
  }

  @override
  void reset() {
    _t = 0;
  }

  Color _hsv(num h, num s, num v) {
    return HSLColor.fromAHSL(
      1,
      ((h.toDouble() % 360) + 360) % 360,
      s.toDouble().clamp(0.0, 1.0),
      (v.toDouble() * 0.55).clamp(0.0, 1.0),
    ).toColor();
  }

  Color _pixel(int x, int y, int n, double t, double s) {
    final nx = x / (n - 1);
    final ny = y / (n - 1);
    final cx = nx - 0.5;
    final cy = ny - 0.5;
    final dist = math.sqrt(cx * cx + cy * cy);

    switch (kind) {
      case 'white':
        final hue = s < 0.5 ? 36.0 : 210.0;
        final sat = (s - 0.5).abs() * 0.7;
        return HSLColor.fromAHSL(1, hue, sat.clamp(0.0, 1.0), 0.88).toColor();
      case 'aurora':
        final wave = math.sin(nx * (4 + s * 6) + t * 1.4) * 0.2 + 0.5;
        final band = math.exp(-math.pow((ny - wave) * 4.2, 2));
        final hue = 120 + math.sin(nx * 3 + t * 0.7) * 55 + s * 60;
        return _hsv(hue, 0.9, band);
      case 'waterfall':
      case 'waterfall4':
        final lanes = kind == 'waterfall4' ? 4.0 : 1.0;
        final lane = ((nx * lanes).floor()) / lanes;
        final streak = math.sin(x * 1.9 + y * 0.45 - t * 6.0) * 0.5 + 0.5;
        final fade = 0.25 + 0.75 * streak;
        final hue = kind == 'waterfall4' ? (lane * 360 + s * 180) : (185 + s * 50 + ny * 25);
        return _hsv(hue, 0.85, fade * (0.4 + 0.6 * (1 - ny * 0.4)));
      case 'pool':
      case 'waves':
        final v = math.sin(nx * (5 + s * 5) + t * 1.8) * 0.5 +
            math.cos(ny * 5 - t * 1.4) * 0.5;
        final bri = (v * 0.5 + 0.5).clamp(0.15, 1.0);
        return _hsv(kind == 'pool' ? 190 + v * 25 : 210 + s * 180 + v * 40, 0.9, bri);
      case 'dna':
        final a = 0.5 + 0.34 * math.sin(ny * 6.28 * (1 + s) + t * 2.2);
        final b = 0.5 - 0.34 * math.sin(ny * 6.28 * (1 + s) + t * 2.2);
        final dA = (nx - a).abs();
        final dB = (nx - b).abs();
        if (dA < 0.09) return _hsv(190 + ny * 90, 1, 1);
        if (dB < 0.09) return _hsv(320 + ny * 90, 1, 1);
        if ((a - b).abs() > 0.12 && y % 2 == 0 && nx > math.min(a, b) && nx < math.max(a, b)) {
          return _hsv(60 + ny * 120, 0.8, 0.45);
        }
        return Colors.black;
      case 'spiro':
      case 'prismata':
        final r = math.sin((nx * 6 + math.cos(t)) * (1 + s) + t) +
            math.cos((ny * 6 + math.sin(t * 0.8)) * (1 + s) - t);
        final bri = math.pow((r * 0.25 + 0.5).clamp(0.0, 1.0), 1.4).toDouble();
        return _hsv(r * 90 + t * 40 + s * 180, 1, bri);
      case 'metaballs':
        var sum = 0.0;
        for (var i = 0; i < 4; i++) {
          final bx = 0.5 + 0.32 * math.sin(t * (0.7 + i * 0.23) + i * 1.9);
          final by = 0.5 + 0.32 * math.cos(t * (0.6 + i * 0.19) + i * 2.4);
          final d2 = (nx - bx) * (nx - bx) + (ny - by) * (ny - by) + 0.012;
          sum += (0.04 + s * 0.02) / d2;
        }
        final v = (sum - 0.7).clamp(0.0, 1.0);
        return _hsv(s * 300 + sum * 45 + t * 25, 0.95, v);
      case 'drops':
        var v = 0.0;
        for (var i = 0; i < 3; i++) {
          final phase = (t * 0.45 + i * 0.33) % 1.0;
          final rx = ((i * 37) % 100) / 100.0 * 0.7 + 0.15;
          final ry = ((i * 61) % 100) / 100.0 * 0.7 + 0.15;
          final d = math.sqrt((nx - rx) * (nx - rx) + (ny - ry) * (ny - ry));
          final ring = math.exp(-math.pow((d - phase * 0.65) * 14, 2));
          v = math.max(v, ring * (1 - phase));
        }
        return _hsv(195 + s * 120, 0.8, v);
      case 'pulse':
      case 'pulseRainbow':
      case 'pulseWhite':
        final wave = (math.sin(dist * (10 + s * 8) - t * 4.0) * 0.5 + 0.5);
        final bri = math.pow(wave, 2).toDouble();
        if (kind == 'pulseWhite') {
          return HSLColor.fromAHSL(1, 40, 0.1, (bri * 0.75).clamp(0.0, 1.0)).toColor();
        }
        final hue = kind == 'pulseRainbow' ? dist * 360 + t * 70 : s * 360;
        return _hsv(hue, 0.95, bri);
      case 'spider':
        final ang = math.atan2(cy, cx);
        final bolt = math.pow((math.sin(ang * 5 + math.sin(dist * 14 - t * 5)) * 0.5 + 0.5), 4).toDouble();
        final core = math.exp(-dist * 3.5);
        return _hsv(260 + s * 100 + bolt * 40, 0.95, (bolt * 0.9 + core).clamp(0.0, 1.0));
      case 'comet':
      case 'cometMulti':
        final count = kind == 'cometMulti' ? 3 : 1;
        var maxV = 0.0;
        var bestH = s * 360;
        for (var i = 0; i < count; i++) {
          final a = t * 2.2 + i * (6.283 / count);
          final bx = 0.5 + 0.34 * math.cos(a);
          final by = 0.5 + 0.34 * math.sin(a * 1.5);
          final d = math.sqrt((nx - bx) * (nx - bx) + (ny - by) * (ny - by));
          final v = math.exp(-d * 9.5);
          if (v > maxV) {
            maxV = v;
            bestH = i * 110 + s * 220 + t * 30;
          }
        }
        return _hsv(bestH, 0.9, maxV);
      case 'balls':
      case 'popcorn':
      case 'swarm':
      case 'attract':
      case 'paintball':
        final count = kind == 'popcorn' ? 5 : 4;
        var r = 0.0;
        var g = 0.0;
        var b = 0.0;
        for (var i = 0; i < count; i++) {
          final bx = 0.15 + 0.7 * (math.sin(t * (1.2 + i * 0.37) + i * 2.1) * 0.5 + 0.5);
          final by = kind == 'balls' || kind == 'popcorn'
              ? 1.0 - ((math.sin(t * (1.6 + i * 0.41) + i) ).abs()) * 0.85
              : 0.15 + 0.7 * (math.cos(t * (1.0 + i * 0.31) + i * 1.7) * 0.5 + 0.5);
          final d = math.sqrt((nx - bx) * (nx - bx) + (ny - by) * (ny - by));
          final v = math.exp(-d * (kind == 'paintball' ? 6.5 : 10.0));
          final c = _hsv(i * (360 / count) + s * 180 + t * 20, 1, v);
          r = math.min(1.0, r + c.r);
          g = math.min(1.0, g + c.g);
          b = math.min(1.0, b + c.b);
        }
        return Color.fromARGB(255, (r * 255).round(), (g * 255).round(), (b * 255).round());
      case 'rain':
      case 'storm':
      case 'colorRain':
      case 'starfall':
        final speedMul = kind == 'starfall' ? 5.5 : 7.0;
        final colSeed = ((x * 73 + 17) % 100) / 100.0;
        final dropPos = ((t * speedMul * (0.6 + colSeed * 0.6) + colSeed * 12) % (n + 6)) - 3;
        final trail = (dropPos - y);
        var v = (trail >= 0 && trail < 4.5) ? (1.0 - trail / 4.5) : 0.0;
        if (kind == 'storm' && (math.sin(t * 9.0) * math.sin(t * 2.7)) > 0.88 && y < 4) {
          return Colors.white;
        }
        final hue = kind == 'colorRain'
            ? (x * 24 + t * 60 + s * 180)
            : (kind == 'starfall' ? 45 + s * 180 : 210.0);
        return _hsv(hue, kind == 'starfall' ? 0.55 : 0.85, v);
      case 'snake':
        final idx = (y * n + (y.isEven ? x : (n - 1 - x))) / (n * n);
        final head = (t * 0.25) % 1.0;
        var diff = head - idx;
        if (diff < 0) diff += 1.0;
        final v = diff < 0.24 ? (1.0 - diff / 0.24) : 0.0;
        return _hsv(idx * 360 + t * 80, 1, v);
      case 'smoke':
      case 'smokeColor':
        final w = math.sin(nx * 5 + math.sin(ny * 4 - t * 1.8) + t) * 0.5 + 0.5;
        final bri = (w * (0.3 + 0.7 * ny)).clamp(0.0, 1.0);
        if (kind == 'smoke') {
          return HSLColor.fromAHSL(1, 210, 0.08, (bri * 0.65).clamp(0.0, 1.0)).toColor();
        }
        return _hsv(nx * 180 + ny * 90 + t * 35 + s * 180, 0.85, bri);
      case 'whirl':
      case 'whirlMulti':
        final ang = math.atan2(cy, cx) + dist * (6 + s * 6) - t * 3.0;
        final v = math.pow((math.sin(ang * 2) * 0.5 + 0.5), 1.6).toDouble();
        final hue = kind == 'whirlMulti' ? (ang * 57.3 + dist * 200) : (18 + v * 35);
        return _hsv(hue, 0.95, v * (1 - dist * 0.5).clamp(0.2, 1.0));
      case 'fireBlue':
      case 'fireGreen':
      case 'fire':
      case 'firefly':
        final flick = math.sin(nx * 9 + t * 2.5) * math.cos(ny * 7 - t * 4.5) * 0.5 + 0.5;
        final heat = ((1.0 - ny) * 0.95 + flick * 0.35 - 0.15).clamp(0.0, 1.0);
        final baseHue = kind == 'fireBlue' ? 210.0 : (kind == 'fireGreen' ? 115.0 : 8.0);
        return _hsv(baseHue + heat * 40, 1, heat);
      case 'fountain':
        final spread = (nx - 0.5).abs();
        final jet = math.exp(-math.pow(spread * (5.5 - ny * 2.5), 2));
        final flow = math.sin(ny * 9 - t * 6.0) * 0.5 + 0.5;
        return _hsv(200 + s * 140 + ny * 60, 0.9, (jet * (0.4 + 0.6 * flow)).clamp(0.0, 1.0));
      case 'fairy':
        final hash = math.sin(x * 12.9898 + y * 78.233) * 43758.5453;
        final seed = hash - hash.floor();
        if (seed < 0.78) return Colors.black;
        final tw = math.pow((math.sin(t * (2.5 + seed * 4) + seed * 20) * 0.5 + 0.5), 2).toDouble();
        return _hsv(seed * 360 + s * 120, 0.75, tw);
      case 'rings':
        final ring = ((dist * (5 + s * 4) - t * 0.8) % 1.0);
        final v = ring < 0.55 ? 1.0 : 0.1;
        return _hsv(((dist * 5).floor() * 65 + t * 30 + s * 180), 0.9, v);
      case 'cube':
      case 'picasso':
        final q = kind == 'cube' ? 4 : 3;
        final gx = (nx * q).floor();
        final gy = (ny * q).floor();
        final hue = ((gx * 57 + gy * 97 + (t * 0.9).floor() * 43) % 360).toDouble();
        final border = ((nx * q) % 1.0 < 0.1 || (ny * q) % 1.0 < 0.1);
        return border && kind == 'cube' ? Colors.black : _hsv(hue + s * 180, 0.9, 0.9);
      case 'sand':
        final col = (math.sin(x * 2.1 + t) * 0.5 + 0.5) * 0.6 + 0.2;
        if (ny < 1 - col) return Colors.black;
        return _hsv(x * 25 + y * 15 + s * 180, 0.95, 0.9);
      case 'clock':
        final isFrame = x == 0 || x == n - 1 || y == 0 || y == n - 1;
        final isDigit = (y >= 5 && y <= 10) && ((x >= 3 && x <= 6) || (x >= 9 && x <= 12));
        final isColon = (x == 7 || x == 8) && (y == 6 || y == 9) && (t.floor().isEven);
        if (isColon || (isDigit && ((x + y) % 2 == 0))) {
          return _hsv(s * 360 + 25, 0.9, 1);
        }
        return isFrame ? _hsv(s * 360 + 25, 0.8, 0.22) : Colors.black;
      case 'text':
        final scroll = (x + (t * 6).floor()) % n;
        final on = y >= 5 && y <= 10 && ((scroll % 5 != 0) && ((y + scroll) % 3 != 0));
        return on ? _hsv(s * 360 + 35, 0.95, 1) : Colors.black;
      default:
        final v = math.sin(nx * 6 + t) * math.cos(ny * 6 - t) * 0.5 + 0.5;
        return _hsv(s * 360 + nx * 120 + t * 35, 0.9, v);
    }
  }
}
''',

    "packages/gyver_lamp_effects/lib/src/widgets/gyver_lamp_effect.dart": r'''import 'dart:ui' as ui;
import 'package:flutter/material.dart';
import 'package:gyver_lamp_effects/src/generators/generators.dart';
import 'package:gyver_lamp_effects/src/models/models.dart';
import 'package:gyver_lamp_effects/src/widgets/widgets.dart';
import 'package:gyver_lamp_icons/gyver_lamp_icons.dart';
import 'package:gyver_lamp_ui/gyver_lamp_ui.dart';

/// Visualizes all 87 [GyverLampEffectType] modes from nikitakiselev/gunner47_v2.
class GyverLampEffect extends StatefulWidget {
  const GyverLampEffect({
    required this.type,
    required this.speed,
    required this.scale,
    this.dimension = 16,
    super.key,
  });

  final GyverLampEffectType type;
  final int speed;
  final int scale;
  final int dimension;

  @override
  State<GyverLampEffect> createState() => _GyverLampEffectState();
}

class _GyverLampEffectState extends State<GyverLampEffect> {
  static final Map<
    GyverLampEffectType,
    FramesGenerator Function({required int dimension})
  > _generators = {
    GyverLampEffectType.whiteColor: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'white'),
    GyverLampEffectType.color: ColorFramesGenerator.new,
    GyverLampEffectType.colors: ColorsFramesGenerator.new,
    GyverLampEffectType.madness: MadnessFramesGenerator.new,
    GyverLampEffectType.clouds: CloudsFramesGenerator.new,
    GyverLampEffectType.lava: LavaFramesGenerator.new,
    GyverLampEffectType.plasma: PlasmaFramesGenerator.new,
    GyverLampEffectType.rainbow: RainbowFramesGenerator.new,
    GyverLampEffectType.rainbowStripes: RainbowStripesFramesGenerator.new,
    GyverLampEffectType.zebra: ZebraFramesGenerator.new,
    GyverLampEffectType.forest: ForestFramesGenerator.new,
    GyverLampEffectType.ocean: OceanFramesGenerator.new,
    GyverLampEffectType.bballs: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'balls'),
    GyverLampEffectType.ballsBounce: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'balls'),
    GyverLampEffectType.popcorn: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'popcorn'),
    GyverLampEffectType.spiro: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'spiro'),
    GyverLampEffectType.prismata: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'prismata'),
    GyverLampEffectType.smokeballs: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'smokeColor'),
    GyverLampEffectType.flame: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'fire'),
    GyverLampEffectType.fire2021: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'fire'),
    GyverLampEffectType.pacific: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'pool'),
    GyverLampEffectType.shadows: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'lava'),
    GyverLampEffectType.dna: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'dna'),
    GyverLampEffectType.flock: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'swarm'),
    GyverLampEffectType.flockNPr: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'swarm'),
    GyverLampEffectType.butterflys: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'swarm'),
    GyverLampEffectType.butterflysLamp: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'firefly'),
    GyverLampEffectType.snakes: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'snake'),
    GyverLampEffectType.nexus: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'nexus'),
    GyverLampEffectType.spheres: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'metaballs'),
    GyverLampEffectType.sinusoid3: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'spiro'),
    GyverLampEffectType.metaballs: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'metaballs'),
    GyverLampEffectType.aurora: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'aurora'),
    GyverLampEffectType.spider: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'spider'),
    GyverLampEffectType.lavalamp: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'metaballs'),
    GyverLampEffectType.liquidlamp: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'metaballs'),
    GyverLampEffectType.liquidlampAuto: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'metaballs'),
    GyverLampEffectType.drops: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'drops'),
    GyverLampEffectType.matrix: MatrixFramesGenerator.new,
    GyverLampEffectType.fire2012: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'fire'),
    GyverLampEffectType.fire2018: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'fire'),
    GyverLampEffectType.fire2020: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'fire'),
    GyverLampEffectType.fire: FireFramesGenerator.new,
    GyverLampEffectType.whirl: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'whirl'),
    GyverLampEffectType.whirlMulti: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'whirlMulti'),
    GyverLampEffectType.magma: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'lava'),
    GyverLampEffectType.lland: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'fireGreen'),
    GyverLampEffectType.waterfall: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'waterfall'),
    GyverLampEffectType.waterfall4in1: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'waterfall4'),
    GyverLampEffectType.pool: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'pool'),
    GyverLampEffectType.pulse: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'pulse'),
    GyverLampEffectType.pulseRainbow: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'pulseRainbow'),
    GyverLampEffectType.pulseWhite: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'pulseWhite'),
    GyverLampEffectType.oscillating: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'spiro'),
    GyverLampEffectType.fountain: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'fountain'),
    GyverLampEffectType.fairy: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'fairy'),
    GyverLampEffectType.comet: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'comet'),
    GyverLampEffectType.cometColor: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'comet'),
    GyverLampEffectType.cometTwo: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'cometMulti'),
    GyverLampEffectType.cometThree: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'cometMulti'),
    GyverLampEffectType.attract: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'attract'),
    GyverLampEffectType.firefly: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'firefly'),
    GyverLampEffectType.fireflyTop: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'fireBlue'),
    GyverLampEffectType.snake: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'snake'),
    GyverLampEffectType.sparkles: SparklesFramesGenerator.new,
    GyverLampEffectType.twinkles: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'fairy'),
    GyverLampEffectType.smoke: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'smoke'),
    GyverLampEffectType.smokeColor: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'smokeColor'),
    GyverLampEffectType.picasso: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'picasso'),
    GyverLampEffectType.waves: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'waves'),
    GyverLampEffectType.sand: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'sand'),
    GyverLampEffectType.rings: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'rings'),
    GyverLampEffectType.cube2d: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'cube'),
    GyverLampEffectType.simpleRain: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'rain'),
    GyverLampEffectType.stormyRain: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'storm'),
    GyverLampEffectType.colorRain: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'colorRain'),
    GyverLampEffectType.rain: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'colorRain'),
    GyverLampEffectType.snow: SnowFramesGenerator.new,
    GyverLampEffectType.starfall: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'starfall'),
    GyverLampEffectType.leapers: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'balls'),
    GyverLampEffectType.fireflies: FirefliesFramesGenerator.new,
    GyverLampEffectType.lighterTraces: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'swarm'),
    GyverLampEffectType.lumenjer: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'prismata'),
    GyverLampEffectType.paintball: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'paintball'),
    GyverLampEffectType.verticalRainbow: VerticalRainbowFramesGenerator.new,
    GyverLampEffectType.clock: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'clock'),
    GyverLampEffectType.text: ({required dimension}) => Gunner47FramesGenerator(dimension: dimension, kind: 'text'),
  };

  final ValueNotifier<bool> _paused = ValueNotifier(false);
  late FramesGenerator _generator;

  @override
  void initState() {
    super.initState();
    _generator = _generators[widget.type]!(dimension: widget.dimension);
  }

  @override
  void didUpdateWidget(GyverLampEffect oldWidget) {
    if (oldWidget.type != widget.type) {
      _generator = _generators[widget.type]!(dimension: widget.dimension);
    }
    super.didUpdateWidget(oldWidget);
  }

  @override
  void dispose() {
    _paused.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context).extension<GyverLampAppTheme>()!;
    return Fidgeter(
      foregroundChild: Positioned(
        bottom: GyverLampSpacings.md,
        right: GyverLampSpacings.md,
        child: ValueListenableBuilder(
          valueListenable: _paused,
          builder: (context, paused, _) {
            return FlatIconButton.large(
              icon: paused ? GyverLampIcons.play : GyverLampIcons.pause,
              onPressed: () {
                _paused.value = !paused;
              },
            );
          },
        ),
      ),
      child: DecoratedBox(
        decoration: BoxDecoration(
          boxShadow: [theme.shadows.shadow4],
        ),
        child: ClipRRect(
          borderRadius: const BorderRadius.all(
            Radius.circular(30),
          ),
          child: AnimatedSwitcher(
            duration: const Duration(milliseconds: 250),
            reverseDuration: const Duration(milliseconds: 250),
            switchInCurve: Curves.easeIn,
            switchOutCurve: Curves.easeOut,
            transitionBuilder: (child, animation) {
              return FadeTransition(
                opacity: animation,
                child: child,
              );
            },
            layoutBuilder: (currentChild, previousChildren) {
              return Stack(
                alignment: Alignment.center,
                children: <Widget>[
                  ...previousChildren.map((e) => Positioned.fill(child: e)),
                  if (currentChild != null) Positioned.fill(child: currentChild),
                ],
              );
            },
            child: Transform.scale(
              key: ValueKey(widget.type),
              scale: 1.1,
              child: ImageFiltered(
                imageFilter: ui.ImageFilter.compose(
                  outer: ui.ImageFilter.blur(
                    sigmaX: _generator.blur,
                    sigmaY: _generator.blur,
                    tileMode: TileMode.mirror,
                  ),
                  inner: ui.ColorFilter.mode(
                    Colors.white.withValues(alpha: 0.05),
                    BlendMode.lighten,
                  ),
                ),
                child: ValueListenableBuilder(
                  valueListenable: _paused,
                  builder: (context, paused, _) {
                    return FramesBuilder(
                      generator: _generator,
                      speed: widget.speed,
                      scale: widget.scale,
                      paused: paused,
                    );
                  },
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}
''',

    "lib/control/widgets/effect.dart": r'''import 'package:flutter/material.dart';
import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:gyver_lamp/control/control.dart';
import 'package:gyver_lamp_effects/gyver_lamp_effects.dart';
import 'package:gyver_lamp_ui/gyver_lamp_ui.dart';

class Effect extends StatefulWidget {
  const Effect({super.key});

  @override
  State<Effect> createState() => _EffectState();
}

class _EffectState extends State<Effect> {
  @override
  Widget build(BuildContext context) {
    return ConstrainedBox(
      constraints: const BoxConstraints(
        maxHeight: 400,
        maxWidth: 400,
      ),
      child: Padding(
        padding: const EdgeInsets.symmetric(
          horizontal: GyverLampSpacings.xxlg * 2,
          vertical: GyverLampSpacings.xxlg,
        ),
        child: AspectRatio(
          aspectRatio: 1,
          child: BlocBuilder<ControlBloc, ControlState>(
            buildWhen: (p, c) {
              return p.mode != c.mode ||
                  p.speed != c.speed ||
                  p.scale != c.scale;
            },
            builder: (context, state) {
              final type = GyverLampEffectType.values[state.mode.index];
              return GyverLampEffect(
                type: type,
                speed: state.speed,
                scale: state.scale,
              );
            },
          ),
        ),
      ),
    );
  }
}
''',

    "lib/control/widgets/mode_picker.dart": r'''import 'package:control_repository/control_repository.dart';
import 'package:flutter/material.dart';
import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:gyver_lamp/control/control.dart';
import 'package:gyver_lamp_ui/gyver_lamp_ui.dart';

const List<String> _ruModeLabels = [
  '0. Белый свет',
  '1. Цвет',
  '2. Смена цвета',
  '3. Безумие',
  '4. Облака',
  '5. Лава',
  '6. Плазма',
  '7. Радуга 3D',
  '8. Павлин',
  '9. Зебра',
  '10. Лес',
  '11. Океан',
  '12. Мячики',
  '13. Мячики без границ',
  '14. Попкорн',
  '15. Спирали',
  '16. Призмата',
  '17. Дымовые шашки',
  '18. Пламя',
  '19. Огонь 2021',
  '20. Тихий океан',
  '21. Тени',
  '22. ДНК',
  '23. Стая',
  '24. Стая и хищник',
  '25. Мотыльки',
  '26. Лампа с мотыльками',
  '27. Змейки',
  '28. Nexus',
  '29. Шары',
  '30. Синусоид',
  '31. Метаболз',
  '32. Северное сияние',
  '33. Плазменная лампа',
  '34. Лавовая лампа',
  '35. Жидкая лампа',
  '36. Жидкая лампа (auto)',
  '37. Капли на стекле',
  '38. Матрица',
  '39. Огонь 2012',
  '40. Огонь 2018',
  '41. Огонь 2020',
  '42. Огонь',
  '43. Вихри пламени',
  '44. Разноцветные вихри',
  '45. Магма',
  '46. Кипение',
  '47. Водопад',
  '48. Водопад 4 в 1',
  '49. Бассейн',
  '50. Пульс',
  '51. Радужный пульс',
  '52. Белый пульс',
  '53. Осциллятор',
  '54. Источник',
  '55. Фея',
  '56. Комета',
  '57. Одноцветная комета',
  '58. Две кометы',
  '59. Три кометы',
  '60. Притяжение',
  '61. Парящий огонь',
  '62. Верховой огонь',
  '63. Радужный змей',
  '64. Конфетти',
  '65. Мерцание',
  '66. Дым',
  '67. Разноцветный дым',
  '68. Пикассо',
  '69. Волны',
  '70. Цветные драже',
  '71. Кодовый замок',
  '72. Кубик Рубика',
  '73. Тучка в банке',
  '74. Гроза в банке',
  '75. Осадки',
  '76. Разноцветный дождь',
  '77. Снегопад',
  '78. Звездопад / Метель',
  '79. Прыгуны',
  '80. Светлячки',
  '81. Светлячки со шлейфом',
  '82. Люменьер',
  '83. Пейнтбол',
  '84. Радуга',
  '85. Часы',
  '86. Бегущая строка',
];

const List<String> _enModeLabels = [
  '0. White Light',
  '1. Color',
  '2. Color Shift',
  '3. Madness',
  '4. Clouds',
  '5. Lava',
  '6. Plasma',
  '7. Rainbow 3D',
  '8. Peacock',
  '9. Zebra',
  '10. Forest',
  '11. Ocean',
  '12. Bouncing Balls',
  '13. Borderless Balls',
  '14. Popcorn',
  '15. Spirograph',
  '16. Prismata',
  '17. Smoke Balls',
  '18. Flame',
  '19. Fire 2021',
  '20. Pacific',
  '21. Shadows',
  '22. DNA',
  '23. Flock',
  '24. Flock & Predator',
  '25. Butterflies',
  '26. Butterfly Lamp',
  '27. Snakes',
  '28. Nexus',
  '29. Spheres',
  '30. Sinusoid',
  '31. Metaballs',
  '32. Aurora',
  '33. Plasma Lamp',
  '34. Lava Lamp',
  '35. Liquid Lamp',
  '36. Liquid Lamp Auto',
  '37. Glass Drops',
  '38. Matrix',
  '39. Fire 2012',
  '40. Fire 2018',
  '41. Fire 2020',
  '42. Fire',
  '43. Flame Whirl',
  '44. Color Whirl',
  '45. Magma',
  '46. Boiling',
  '47. Waterfall',
  '48. Waterfall 4-in-1',
  '49. Pool',
  '50. Pulse',
  '51. Rainbow Pulse',
  '52. White Pulse',
  '53. Oscillator',
  '54. Fountain',
  '55. Fairy',
  '56. Comet',
  '57. Color Comet',
  '58. Two Comets',
  '59. Three Comets',
  '60. Attract',
  '61. Floating Fire',
  '62. Top Fire',
  '63. Rainbow Snake',
  '64. Confetti',
  '65. Twinkles',
  '66. Smoke',
  '67. Color Smoke',
  '68. Picasso',
  '69. Waves',
  '70. Colored Dragee',
  '71. Combination Lock',
  '72. Rubik Cube',
  '73. Cloud in a Jar',
  '74. Storm in a Jar',
  '75. Precipitation',
  '76. Color Rain',
  '77. Snowfall',
  '78. Starfall',
  '79. Leapers',
  '80. Fireflies',
  '81. Firefly Trails',
  '82. Lumenjer',
  '83. Paintball',
  '84. Rainbow',
  '85. Clock',
  '86. Scrolling Text',
];

class ModePicker extends StatelessWidget {
  const ModePicker({super.key});

  @override
  Widget build(BuildContext context) {
    final lang = Localizations.localeOf(context).languageCode;
    final labels = lang == 'en' ? _enModeLabels : _ruModeLabels;
    return BlocBuilder<ControlBloc, ControlState>(
      buildWhen: (p, c) => p.mode != c.mode,
      builder: (context, state) {
        return CustomDropdownButton<GyverLampMode>(
          items: GyverLampMode.values.map((mode) {
            return CustomDropdownMenuItem(
              value: mode,
              label: labels[mode.index],
            );
          }).toList(),
          selected: state.mode,
          onChanged: (mode) {
            context.read<ControlBloc>().add(ModeUpdated(mode: mode));
          },
        );
      },
    );
  }
}
''',

    "lib/control/widgets/alarm_sheet.dart": r'''import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:ui' show FontFeature;

import 'package:control_repository/control_repository.dart';
import 'package:flutter/material.dart';
import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:gyver_lamp/control/control.dart';

const List<int> _dawnMinutes = [5, 10, 15, 20, 25, 30, 40, 50, 60];
const List<String> _daysRu = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'];
const List<String> _daysEn = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];

/// Opens the gunner47_v2 sheet for Dawn Alarm, Clock sync, and Running Text.
Future<void> showAlarmSheet(BuildContext context) async {
  final bloc = context.read<ControlBloc>();
  final conn = bloc.state.connectionData;
  await showModalBottomSheet<void>(
    context: context,
    isScrollControlled: true,
    useSafeArea: true,
    showDragHandle: true,
    builder: (_) => BlocProvider.value(
      value: bloc,
      child: _AlarmSheet(
        address: conn?.address,
        port: conn?.port,
      ),
    ),
  );
}

class _AlarmSheet extends StatefulWidget {
  const _AlarmSheet({
    required this.address,
    required this.port,
  });

  final String? address;
  final int? port;

  @override
  State<_AlarmSheet> createState() => _AlarmSheetState();
}

class _AlarmSheetState extends State<_AlarmSheet> {
  final List<bool> _enabled = List<bool>.filled(7, false);
  final List<int> _minutes = List<int>.filled(7, 420); // 07:00
  final List<bool> _schEnabled = List<bool>.filled(7, false);
  final List<int> _schStart = List<int>.filled(7, 480); // 08:00
  final List<int> _schEnd = List<int>.filled(7, 1380); // 23:00
  final TextEditingController _textController = TextEditingController();
  int _dawnMode = 1; // 1..9 -> 5..60 min
  bool _loading = false;
  bool _scheduleSupported = false;
  bool _scheduleChecked = false;
  String? _status;
  String? _error;

  @override
  void initState() {
    super.initState();
    if (widget.address != null && widget.port != null) {
      unawaited(_loadAll());
    }
  }

  Future<void> _loadAll() async {
    await _send('ALM_GET');
    final ok = await _send('SCH_GET', silentTimeout: true);
    if (mounted) {
      setState(() {
        _scheduleChecked = true;
        if (!ok) _scheduleSupported = false;
      });
    }
  }

  @override
  void dispose() {
    _textController.dispose();
    super.dispose();
  }

  Future<bool> _send(
    String command, {
    bool expectReply = true,
    bool silentTimeout = false,
    String? successMessage,
  }) async {
    final address = widget.address;
    final port = widget.port;
    if (address == null || port == null) {
      return false;
    }
    setState(() {
      _loading = true;
      if (!silentTimeout) {
        _error = null;
        _status = null;
      }
    });

    RawDatagramSocket? socket;
    StreamSubscription<RawSocketEvent>? sub;
    try {
      socket = await RawDatagramSocket.bind(InternetAddress.anyIPv4, 0);
      final target = InternetAddress.tryParse(address) ??
          (await InternetAddress.lookup(address)).first;
      socket.send(utf8.encode(command), target, port);

      if (!expectReply) {
        if (mounted && successMessage != null) {
          setState(() {
            _status = successMessage;
          });
        }
        return true;
      }

      final completer = Completer<String>();
      sub = socket.listen((event) {
        if (event == RawSocketEvent.read) {
          final dg = socket?.receive();
          if (dg != null && !completer.isCompleted) {
            completer.complete(utf8.decode(dg.data, allowMalformed: true).trim());
          }
        }
      });

      final reply = await completer.future.timeout(const Duration(seconds: 3));
      _parseReply(reply);
      if (mounted && successMessage != null) {
        setState(() {
          _status = successMessage;
        });
      }
      return true;
    } on TimeoutException {
      if (mounted && !silentTimeout) {
        setState(() {
          _error = 'Лампа не ответила на $command';
        });
      }
      return false;
    } catch (e) {
      if (mounted && !silentTimeout) {
        setState(() {
          _error = 'Ошибка связи: $e';
        });
      }
      return false;
    } finally {
      await sub?.cancel();
      socket?.close();
      if (mounted) {
        setState(() {
          _loading = false;
        });
      }
    }
  }

  void _parseReply(String reply) {
    final parts = reply.split(RegExp(r'\s+'));
    if (!mounted) return;

    // gunner47_v2 format: ALMS s1..s7 t1..t7 dawnMode(1..9)
    if (reply.startsWith('ALMS') && parts.length >= 16) {
      setState(() {
        for (var i = 0; i < 7; i++) {
          _enabled[i] = (int.tryParse(parts[1 + i]) ?? 0) == 1;
          _minutes[i] = (int.tryParse(parts[8 + i]) ?? 420).clamp(0, 1439);
        }
        _dawnMode = (int.tryParse(parts[15]) ?? 1).clamp(1, 9);
      });
      return;
    }

    // Weekly schedule patch format: SCH s1..s7 st1..st7 en1..en7
    if (reply.startsWith('SCH') && parts.length >= 22) {
      setState(() {
        _scheduleSupported = true;
        _scheduleChecked = true;
        for (var i = 0; i < 7; i++) {
          _schEnabled[i] = (int.tryParse(parts[1 + i]) ?? 0) == 1;
          _schStart[i] = (int.tryParse(parts[8 + i]) ?? 480).clamp(0, 1439);
          _schEnd[i] = (int.tryParse(parts[15 + i]) ?? 1380).clamp(0, 1439);
        }
      });
    }
  }

  String _fmt(int totalMinutes) {
    final h = (totalMinutes ~/ 60).toString().padLeft(2, '0');
    final m = (totalMinutes % 60).toString().padLeft(2, '0');
    return '$h:$m';
  }

  Future<void> _pickTime(int dayIndex) async {
    final initial = TimeOfDay(
      hour: _minutes[dayIndex] ~/ 60,
      minute: _minutes[dayIndex] % 60,
    );
    final picked = await showTimePicker(
      context: context,
      initialTime: initial,
    );
    if (picked == null || !mounted) {
      return;
    }
    final mins = picked.hour * 60 + picked.minute;
    setState(() {
      _minutes[dayIndex] = mins;
    });
    await _send('ALM_SET${dayIndex + 1} $mins');
  }

  Future<void> _pickScheduleTime(int dayIndex, {required bool isStart}) async {
    final current = isStart ? _schStart[dayIndex] : _schEnd[dayIndex];
    final initial = TimeOfDay(
      hour: current ~/ 60,
      minute: current % 60,
    );
    final picked = await showTimePicker(
      context: context,
      initialTime: initial,
    );
    if (picked == null || !mounted) {
      return;
    }
    final mins = picked.hour * 60 + picked.minute;
    setState(() {
      if (isStart) {
        _schStart[dayIndex] = mins;
      } else {
        _schEnd[dayIndex] = mins;
      }
    });
    await _send(
      'SCH_SET${dayIndex + 1} ${_schStart[dayIndex]} ${_schEnd[dayIndex]}',
    );
  }

  Future<void> _syncManualTime(bool isEn) async {
    final now = DateTime.now();
    final hh = now.hour.toString().padLeft(2, '0');
    final mm = now.minute.toString().padLeft(2, '0');
    final d = now.weekday; // 1 (Mon) .. 7 (Sun)
    await _send(
      'TXT-time=$hh:$mm $d',
      expectReply: false,
      successMessage: isEn
          ? 'Sent $hh:$mm (day $d)'
          : 'Отправлено $hh:$mm (день $d). При успехе лампа мигнёт синим.',
    );
  }

  Future<void> _syncTimestamp(bool isEn) async {
    final now = DateTime.now();
    final localEpoch =
        (now.millisecondsSinceEpoch ~/ 1000) + now.timeZoneOffset.inSeconds;
    await _send(
      'GET $localEpoch',
      expectReply: true,
      successMessage: isEn ? 'Timestamp sent' : 'Время передано через GET.',
    );
  }

  Future<void> _sendRunningText(bool isEn) async {
    final text = _textController.text.trim();
    if (text.isEmpty) {
      setState(() {
        _error = isEn ? 'Enter text first' : 'Введите текст бегущей строки';
      });
      return;
    }
    await _send(
      'TXT-$text',
      expectReply: false,
      successMessage: isEn ? 'Text sent' : 'Текст отправлен на лампу.',
    );
    if (mounted) {
      context.read<ControlBloc>().add(
            const ModeUpdated(mode: GyverLampMode.text),
          );
    }
  }

  Future<void> _confirmAndSendNetworkCommand({
    required bool isEn,
    required String command,
    required String title,
    required String message,
    required String successMessage,
  }) async {
    final confirmed = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text(title),
        content: Text(message),
        actions: [
          TextButton(
            onPressed: () => Navigator.of(ctx).pop(false),
            child: Text(isEn ? 'Cancel' : 'Отмена'),
          ),
          FilledButton(
            onPressed: () => Navigator.of(ctx).pop(true),
            child: Text(isEn ? 'Continue' : 'Подтвердить'),
          ),
        ],
      ),
    );
    if (confirmed != true || !mounted) return;
    await _send(
      command,
      expectReply: false,
      successMessage: successMessage,
    );
  }

  @override
  Widget build(BuildContext context) {
    final isEn = Localizations.localeOf(context).languageCode == 'en';
    final days = isEn ? _daysEn : _daysRu;
    final connected = widget.address != null && widget.port != null;

    return DefaultTabController(
      length: 5,
      child: Padding(
        padding: EdgeInsets.only(
          left: 16,
          right: 16,
          bottom: 16 + MediaQuery.viewInsetsOf(context).bottom,
        ),
        child: ConstrainedBox(
          constraints: BoxConstraints(
            maxHeight: MediaQuery.sizeOf(context).height * 0.85,
          ),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  Expanded(
                    child: Text(
                      isEn ? 'Lamp Functions' : 'Будильник и расписание',
                      style: Theme.of(context).textTheme.titleLarge,
                    ),
                  ),
                  if (connected)
                    IconButton(
                      tooltip: isEn ? 'Refresh' : 'Обновить',
                      onPressed: _loading ? null : () => unawaited(_loadAll()),
                      icon: const Icon(Icons.refresh_rounded),
                    ),
                ],
              ),
              if (!connected)
                Padding(
                  padding: const EdgeInsets.symmetric(vertical: 20),
                  child: Text(
                    isEn
                        ? 'Connect to the lamp first.'
                        : 'Сначала подключитесь к лампе, чтобы отправлять команды.',
                  ),
                )
              else ...[
                TabBar(
                  isScrollable: true,
                  tabAlignment: TabAlignment.start,
                  tabs: [
                    Tab(text: isEn ? 'Alarm' : 'Будильник'),
                    Tab(text: isEn ? 'Schedule' : 'Расписание'),
                    Tab(text: isEn ? 'Clock' : 'Часы'),
                    Tab(text: isEn ? 'Text' : 'Текст'),
                    Tab(text: isEn ? 'Wi-Fi / AP' : 'Сеть / AP'),
                  ],
                ),
                if (_loading) const LinearProgressIndicator(),
                if (_error != null)
                  Padding(
                    padding: const EdgeInsets.only(top: 8),
                    child: Text(
                      _error!,
                      style: TextStyle(
                        color: Theme.of(context).colorScheme.error,
                        fontSize: 12,
                      ),
                    ),
                  ),
                if (_status != null)
                  Padding(
                    padding: const EdgeInsets.only(top: 8),
                    child: Text(
                      _status!,
                      style: TextStyle(
                        color: Theme.of(context).colorScheme.primary,
                        fontSize: 12,
                      ),
                    ),
                  ),
                const SizedBox(height: 8),
                SizedBox(
                  height: 360,
                  child: TabBarView(
                    children: [
                      // Tab 1: Dawn Alarm
                      Column(
                        children: [
                          Row(
                            children: [
                              Text(
                                isEn ? 'Dawn duration:' : 'Рассвет за:',
                                style: Theme.of(context).textTheme.bodyMedium,
                              ),
                              const SizedBox(width: 12),
                              Expanded(
                                child: DropdownButton<int>(
                                  isExpanded: true,
                                  value: _dawnMode,
                                  items: [
                                    for (var i = 0; i < _dawnMinutes.length; i++)
                                      DropdownMenuItem<int>(
                                        value: i + 1,
                                        child: Text(
                                          isEn
                                              ? '${_dawnMinutes[i]} min'
                                              : '${_dawnMinutes[i]} мин',
                                        ),
                                      ),
                                  ],
                                  onChanged: _loading
                                      ? null
                                      : (val) {
                                          if (val == null) return;
                                          setState(() => _dawnMode = val);
                                          unawaited(_send('DAWN$val'));
                                        },
                                ),
                              ),
                            ],
                          ),
                          const Divider(height: 1),
                          Expanded(
                            child: ListView.separated(
                              itemCount: 7,
                              separatorBuilder: (_, __) =>
                                  const Divider(height: 1),
                              itemBuilder: (context, i) {
                                return ListTile(
                                  contentPadding: EdgeInsets.zero,
                                  title: Text(days[i]),
                                  trailing: Row(
                                    mainAxisSize: MainAxisSize.min,
                                    children: [
                                      TextButton(
                                        onPressed: _loading
                                            ? null
                                            : () => _pickTime(i),
                                        child: Text(
                                          _fmt(_minutes[i]),
                                          style: const TextStyle(
                                            fontSize: 16,
                                            fontFeatures: [
                                              FontFeature.tabularFigures(),
                                            ],
                                          ),
                                        ),
                                      ),
                                      Switch(
                                        value: _enabled[i],
                                        onChanged: _loading
                                            ? null
                                            : (val) {
                                                setState(
                                                  () => _enabled[i] = val,
                                                );
                                                unawaited(
                                                  _send(
                                                    'ALM_SET${i + 1} ${val ? "ON" : "OFF"}',
                                                  ),
                                                );
                                              },
                                      ),
                                    ],
                                  ),
                                );
                              },
                            ),
                          ),
                        ],
                      ),
                      // Tab 2: Weekly Schedule (autonomous on ESP8266, dawn alarm has priority)
                      Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          if (_scheduleChecked && !_scheduleSupported)
                            Padding(
                              padding: const EdgeInsets.only(bottom: 8),
                              child: Text(
                                isEn
                                    ? 'Lamp did not answer SCH_GET. Flash gunner47_v2 with apply_gunner47_schedule.py to enable autonomous weekly schedule.'
                                    : 'Лампа не ответила на SCH_GET. Прошейте ESP8266 патчем apply_gunner47_schedule.py, чтобы расписание работало автономно и не мешало будильнику.',
                                style: TextStyle(
                                  color: Theme.of(context).colorScheme.error,
                                  fontSize: 12,
                                ),
                              ),
                            )
                          else
                            Padding(
                              padding: const EdgeInsets.only(bottom: 8),
                              child: Text(
                                isEn
                                    ? 'Dawn alarm always has priority over the schedule — even if the alarm rings before the scheduled start.'
                                    : 'Будильник-рассвет всегда имеет приоритет: он сработает, даже если его время раньше начала работы по графику.',
                                style: Theme.of(context).textTheme.bodySmall,
                              ),
                            ),
                          const Divider(height: 1),
                          Expanded(
                            child: ListView.separated(
                              itemCount: 7,
                              separatorBuilder: (_, __) =>
                                  const Divider(height: 1),
                              itemBuilder: (context, i) {
                                final overnight = _schStart[i] > _schEnd[i];
                                return ListTile(
                                  contentPadding: EdgeInsets.zero,
                                  title: Text(
                                    overnight
                                        ? '${days[i]} (+1)'
                                        : days[i],
                                  ),
                                  trailing: Row(
                                    mainAxisSize: MainAxisSize.min,
                                    children: [
                                      TextButton(
                                        style: TextButton.styleFrom(
                                          padding: const EdgeInsets.symmetric(
                                            horizontal: 6,
                                          ),
                                          minimumSize: const Size(0, 36),
                                        ),
                                        onPressed: _loading
                                            ? null
                                            : () => _pickScheduleTime(
                                                  i,
                                                  isStart: true,
                                                ),
                                        child: Text(
                                          _fmt(_schStart[i]),
                                          style: const TextStyle(
                                            fontSize: 14,
                                            fontFeatures: [
                                              FontFeature.tabularFigures(),
                                            ],
                                          ),
                                        ),
                                      ),
                                      const Text('–'),
                                      TextButton(
                                        style: TextButton.styleFrom(
                                          padding: const EdgeInsets.symmetric(
                                            horizontal: 6,
                                          ),
                                          minimumSize: const Size(0, 36),
                                        ),
                                        onPressed: _loading
                                            ? null
                                            : () => _pickScheduleTime(
                                                  i,
                                                  isStart: false,
                                                ),
                                        child: Text(
                                          _fmt(_schEnd[i]),
                                          style: const TextStyle(
                                            fontSize: 14,
                                            fontFeatures: [
                                              FontFeature.tabularFigures(),
                                            ],
                                          ),
                                        ),
                                      ),
                                      Switch(
                                        value: _schEnabled[i],
                                        onChanged: _loading
                                            ? null
                                            : (val) {
                                                setState(
                                                  () => _schEnabled[i] = val,
                                                );
                                                unawaited(
                                                  _send(
                                                    'SCH_SET${i + 1} ${val ? "ON" : "OFF"}',
                                                  ),
                                                );
                                              },
                                      ),
                                    ],
                                  ),
                                );
                              },
                            ),
                          ),
                        ],
                      ),
                      // Tab 3: Clock
                      ListView(
                        padding: const EdgeInsets.only(top: 8),
                        children: [
                          Text(
                            isEn
                                ? 'In Wi-Fi mode the lamp syncs time automatically via NTP. Without internet, sync it from your phone:'
                                : 'При подключении к Wi-Fi лампа сама берёт время по NTP. Если интернета нет — передайте время с телефона:',
                            style: Theme.of(context).textTheme.bodySmall,
                          ),
                          const SizedBox(height: 16),
                          FilledButton.icon(
                            onPressed:
                                _loading ? null : () => _syncManualTime(isEn),
                            icon: const Icon(Icons.schedule_rounded),
                            label: Text(
                              isEn
                                  ? 'Sync time (TXT-time)'
                                  : 'Синхронизировать (TXT-time)',
                            ),
                          ),
                          const SizedBox(height: 8),
                          OutlinedButton.icon(
                            onPressed:
                                _loading ? null : () => _syncTimestamp(isEn),
                            icon: const Icon(Icons.sync_rounded),
                            label: Text(
                              isEn
                                  ? 'Sync via GET timestamp'
                                  : 'Передать через GET timestamp',
                            ),
                          ),
                          const SizedBox(height: 16),
                          OutlinedButton.icon(
                            onPressed: () {
                              context.read<ControlBloc>().add(
                                    const ModeUpdated(
                                      mode: GyverLampMode.clock,
                                    ),
                                  );
                            },
                            icon: const Icon(Icons.access_time_rounded),
                            label: Text(
                              isEn
                                  ? 'Switch to 85. Clock'
                                  : 'Включить режим «85. Часы»',
                            ),
                          ),
                          const SizedBox(height: 12),
                          Text(
                            isEn
                                ? 'Tip: adjust clock color using the Scale slider on the main screen.'
                                : 'Подсказка: цвет цифр меняется ползунком «Масштаб» на главном экране. Команда TXT-time работает, если в прошивке включён USE_MANUAL_TIME_SETTING.',
                            style: Theme.of(context).textTheme.bodySmall,
                          ),
                        ],
                      ),
                      // Tab 3: Running Text
                      ListView(
                        padding: const EdgeInsets.only(top: 8),
                        children: [
                          TextField(
                            controller: _textController,
                            textInputAction: TextInputAction.send,
                            onSubmitted: (_) => _sendRunningText(isEn),
                            decoration: InputDecoration(
                              border: const OutlineInputBorder(),
                              labelText: isEn
                                  ? 'Running text message'
                                  : 'Текст бегущей строки',
                              hintText: isEn
                                  ? 'Hello GyverLamp!'
                                  : 'Привет, лампа!',
                            ),
                          ),
                          const SizedBox(height: 12),
                          FilledButton.icon(
                            onPressed:
                                _loading ? null : () => _sendRunningText(isEn),
                            icon: const Icon(Icons.send_rounded),
                            label: Text(
                              isEn
                                  ? 'Send & show text (86)'
                                  : 'Отправить и включить «86. Текст»',
                            ),
                          ),
                          const SizedBox(height: 8),
                          OutlinedButton.icon(
                            onPressed: () {
                              context.read<ControlBloc>().add(
                                    const ModeUpdated(
                                      mode: GyverLampMode.text,
                                    ),
                                  );
                            },
                            icon: const Icon(Icons.text_fields_rounded),
                            label: Text(
                              isEn
                                  ? 'Switch to 86. Scrolling Text'
                                  : 'Просто включить «86. Бегущая строка»',
                            ),
                          ),
                          const SizedBox(height: 12),
                          Text(
                            isEn
                                ? 'Tip: adjust scrolling speed and color with the Speed and Scale sliders.'
                                : 'Подсказка: скорость прокрутки и цвет текста регулируются ползунками «Скорость» и «Масштаб» на главном экране.',
                            style: Theme.of(context).textTheme.bodySmall,
                          ),
                        ],
                      ),
                      // Tab 5: Network / AP Mode (uses USE_SECRET_COMMANDS)
                      ListView(
                        padding: const EdgeInsets.only(top: 8),
                        children: [
                          Text(
                            isEn
                                ? 'Switch the lamp between Access Point (AP) mode and home Wi-Fi client mode, or reset saved Wi-Fi credentials to reopen the setup portal.'
                                : 'Переключайте лампу между режимом точки доступа (AP) и клиентом домашнего Wi-Fi или сбросьте сохранённую сеть для повторного входа в портал настройки.',
                            style: Theme.of(context).textTheme.bodySmall,
                          ),
                          const SizedBox(height: 16),
                          FilledButton.icon(
                            onPressed: _loading
                                ? null
                                : () => _confirmAndSendNetworkCommand(
                                      isEn: isEn,
                                      command: 'TXT-esp_mode=0',
                                      title: isEn
                                          ? 'Switch to AP mode?'
                                          : 'Включить точку доступа (AP)?',
                                      message: isEn
                                          ? 'The lamp will restart as Wi-Fi network "GyverLamp" (password: 12345678, IP: 192.168.4.1).'
                                          : 'Лампа мигнёт синим и перезагрузится в режим точки доступа «GyverLamp» (пароль 12345678, IP 192.168.4.1).',
                                      successMessage: isEn
                                          ? 'Sent TXT-esp_mode=0. Connect to Wi-Fi "GyverLamp".'
                                          : 'Отправлено TXT-esp_mode=0. Подключайтесь к сети «GyverLamp».',
                                    ),
                            icon: const Icon(Icons.wifi_tethering_rounded),
                            label: Text(
                              isEn
                                  ? 'Switch to AP mode (GyverLamp)'
                                  : 'Режим точки доступа (AP)',
                            ),
                          ),
                          const SizedBox(height: 8),
                          OutlinedButton.icon(
                            onPressed: _loading
                                ? null
                                : () => _confirmAndSendNetworkCommand(
                                      isEn: isEn,
                                      command: 'TXT-esp_mode=1',
                                      title: isEn
                                          ? 'Switch to Wi-Fi client?'
                                          : 'Переключить в Wi-Fi клиент?',
                                      message: isEn
                                          ? 'The lamp will restart and connect to your saved router (or open the setup portal if none is saved).'
                                          : 'Лампа перезагрузится и подключится к роутеру (если сеть не задана, откроется портал настройки GyverLamp).',
                                      successMessage: isEn
                                          ? 'Sent TXT-esp_mode=1.'
                                          : 'Отправлено TXT-esp_mode=1. Лампа перезагружается.',
                                    ),
                            icon: const Icon(Icons.wifi_rounded),
                            label: Text(
                              isEn
                                  ? 'Switch to Wi-Fi client mode'
                                  : 'Режим Wi-Fi клиента (роутер)',
                            ),
                          ),
                          const SizedBox(height: 8),
                          OutlinedButton.icon(
                            onPressed: _loading
                                ? null
                                : () => _confirmAndSendNetworkCommand(
                                      isEn: isEn,
                                      command: 'TXT-reset=wifi',
                                      title: isEn
                                          ? 'Reset saved Wi-Fi?'
                                          : 'Сбросить настройки Wi-Fi?',
                                      message: isEn
                                          ? 'Saved router SSID and password will be erased. After restart, connect to "GyverLamp" (12345678) and open 192.168.4.1.'
                                          : 'Сохранённые имя сети и пароль будут стёрты. После перезагрузки подключитесь к «GyverLamp» (12345678) и откройте 192.168.4.1.',
                                      successMessage: isEn
                                          ? 'Sent TXT-reset=wifi.'
                                          : 'Отправлено TXT-reset=wifi. Настройки Wi-Fi сброшены.',
                                    ),
                            icon: const Icon(Icons.restart_alt_rounded),
                            label: Text(
                              isEn
                                  ? 'Reset Wi-Fi (setup portal)'
                                  : 'Сбросить Wi-Fi (портал настройки)',
                            ),
                          ),
                          const SizedBox(height: 12),
                          Text(
                            isEn
                                ? 'Physical button shortcut: 7 quick clicks toggle AP <-> Wi-Fi client mode.'
                                : 'С физической кнопки: 7 быстрых нажатий переключают режим «Точка доступа ↔ Wi-Fi клиент» (лампа мигнёт красным 3 сек и перезагрузится).',
                            style: Theme.of(context).textTheme.bodySmall,
                          ),
                        ],
                      ),
                    ],
                  ),
                ),
              ],
            ],
          ),
        ),
      ),
    );
  }
}
''',

    "lib/control/widgets/app_bar.dart": r'''import 'package:flutter/material.dart';
import 'package:flutter_bloc/flutter_bloc.dart';
import 'package:gyver_lamp/connection/connection.dart';
import 'package:gyver_lamp/control/control.dart';
import 'package:gyver_lamp/control/widgets/alarm_sheet.dart';
import 'package:gyver_lamp/settings/view/view.dart';
import 'package:gyver_lamp_icons/gyver_lamp_icons.dart';
import 'package:gyver_lamp_ui/gyver_lamp_ui.dart';

class ControlAppBar extends StatelessWidget implements PreferredSizeWidget {
  const ControlAppBar({super.key});

  @override
  Size get preferredSize => kCustomAppBarSize;

  @override
  Widget build(BuildContext context) {
    return CustomAppBar(
      padding: const EdgeInsets.symmetric(
        horizontal: GyverLampSpacings.xlgsm,
      ),
      leading: const ConnectionStatusIndicator(),
      actions: [
        IconButton(
          tooltip: 'Будильник, расписание, часы, текст, сеть',
          icon: const Icon(Icons.alarm_rounded),
          onPressed: () {
            showAlarmSheet(context);
          },
        ),
        FlatIconButton.medium(
          icon: GyverLampIcons.settings,
          onPressed: () {
            Navigator.of(context).push(
              SettingsPage.route(),
            );
          },
        ),
        BlocBuilder<ControlBloc, ControlState>(
          buildWhen: (p, c) => p.isOn != c.isOn,
          builder: (context, state) {
            return Switcher(
              value: state.isOn,
              onChanged: (isOn) {
                context.read<ControlBloc>().add(
                  PowerToggled(isOn: isOn),
                );
              },
            );
          },
        ),
      ],
    );
  }
}
''',
}

for rel_path, content in FILES.items():
    target = Path(rel_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")
    print(f"Updated: {rel_path}")

# Export new Gunner47FramesGenerator from generators.dart
gen_exports = Path("packages/gyver_lamp_effects/lib/src/generators/generators.dart")
export_line = "export 'gunner47_frames_generator.dart';"
text = gen_exports.read_text(encoding="utf-8")
if export_line not in text:
    gen_exports.write_text(text.rstrip() + "\n" + export_line + "\n", encoding="utf-8")
    print("Updated: generators.dart")

print("Done: 87 gunner47_v2 effects + Alarm, Schedule, Clock, Running Text and Wi-Fi/AP mode installed.")
