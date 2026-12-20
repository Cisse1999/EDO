globals [releves jour pic jour-pic]
turtles-own [etat prochain]

to setup
  clear-all
  random-seed graine
  set releves [3 8 26 76 225 298 258 233 189 128 68 29 14 4]
  ask patches [ set pcolor 1 ]
  create-turtles 763 [
    setxy ((who mod 35) - 17) (10 - floor (who / 35))
    set etat "S"
    set size 0.83
  ]
  ask n-of 3 turtles [ set etat "I" ]
  set pic 3
  afficher
  reset-ticks
end

to go
  if jour >= 13 [ stop ]
  ; Tous les agents utilisent le même état de départ.
  let proportion (infectieux / count turtles)
  ask turtles [
    set prochain etat
    if etat = "S" and random-float 1 < (1 - exp (0 - beta * proportion))
      [ set prochain "I" ]
    if etat = "I" and random-float 1 < gamma
      [ set prochain "R" ]
  ]
  ask turtles [ set etat prochain ]
  set jour jour + 1
  if infectieux > pic [ set pic infectieux set jour-pic jour ]
  afficher
  tick
end

to afficher
  ask turtles [
    if etat = "S" [ set color turquoise ]
    if etat = "I" [ set color orange ]
    if etat = "R" [ set color sky ]
  ]
  if (susceptibles + infectieux + retires) != 763 [ error "Population incohérente" ]
end

to-report susceptibles
  report count turtles with [etat = "S"]
end
to-report infectieux
  report count turtles with [etat = "I"]
end
to-report retires
  report count turtles with [etat = "R"]
end
to-report alites
  report item jour releves
end
to-report ajustement
  report exp (-0.10608581 * jour ^ 2 + 1.39188816 * jour + 1.05803317)
end
@#$#@#$#@
GRAPHICS-WINDOW
10
155
473
449
-1
-1
13.0
1
12
1
1
1
0
0
0
1
-17
17
-11
10
1
1
1
jours
2.0

BUTTON
10
48
160
87
Initialiser
setup
NIL
1
T
OBSERVER
NIL
NIL
NIL
NIL
1

BUTTON
166
48
316
87
Un jour
go
NIL
1
T
OBSERVER
NIL
NIL
NIL
NIL
1

BUTTON
322
48
472
87
Lecture / Pause
go
T
1
T
OBSERVER
NIL
NIL
NIL
NIL
1

SLIDER
10
96
160
131
beta
beta
0
4
1.8
0.1
1
NIL
HORIZONTAL

SLIDER
166
96
316
131
gamma
gamma
0
1
0.5
0.05
1
NIL
HORIZONTAL

SLIDER
322
96
472
131
graine
graine
0
100
42
1
1
NIL
HORIZONTAL

MONITOR
10
460
160
509
S • sensibles
susceptibles
0
1
11

MONITOR
166
460
316
509
I • infectieux
infectieux
0
1
11

MONITOR
322
460
472
509
R • retirés
retires
0
1
11

MONITOR
10
515
160
564
Alités observés
alites
0
1
11

MONITOR
166
515
316
564
Pic simulé
pic
0
1
11

MONITOR
322
515
472
564
Jour du pic
jour-pic
0
1
11

TEXTBOX
10
10
480
45
GRIPPE   /   Internat anglais • 1978
18
0
1

PLOT
485
10
1010
282
Simulation SIR • 763 élèves
Jour
Effectif
0
13
0
800
false
true
"" ""
PENS
"S" 1.0 0 -10899396 true "" "plot susceptibles"
"I" 1.0 0 -955883 true "" "plot infectieux"
"R" 1.0 0 -13791810 true "" "plot retires"

PLOT
485
290
1010
567
Élèves alités • données et ajustement
Jour
Effectif
0
13
0
320
false
true
"" ""
PENS
"Relevés" 1.0 2 -2674135 true "" "plot alites"
"Gaussienne" 1.0 0 -13345367 true "" "plot ajustement"
@#$#@#$#@
## UTILISATION
Initialiser puis Un jour ou Lecture / Pause. Jour 0 = 22 janvier 1978.
Réinitialiser après chaque changement de paramètres.

## DEUX LECTURES
En haut, expérience SIR pédagogique en population homogène. Chaque disque
représente un élève simulé. La position est un simple repère visuel.
En bas, effectifs réellement alités et ajustement descriptif gaussien.
Être alité et être infectieux sont deux états distincts.

## PARAMÈTRES
beta pondère la proportion infectieuse. gamma est la probabilité quotidienne
de retrait. graine fixe la suite aléatoire. Les valeurs sont illustratives.
Les 3 agents initiaux sont une hypothèse. Aucun élève réel n'est identifié.

## SOURCE
British Medical Journal (1978), Influenza in a boarding school, p. 578.
Série influenza_england_1978_school du paquet outbreaks, colonne in_bed.
@#$#@#$#@
default
false
0
Circle -7500403 true true 0 0 300
@#$#@#$#@
NetLogo 6.4.0
@#$#@#$#@
setup
repeat 5 [ go ]
@#$#@#$#@
@#$#@#$#@
<experiments>
  <experiment name="controle" repetitions="1" runMetricsEveryStep="true">
    <setup>setup</setup>
    <go>go</go>
    <timeLimit steps="13"/>
    <metric>jour</metric>
    <metric>susceptibles</metric>
    <metric>infectieux</metric>
    <metric>retires</metric>
    <metric>alites</metric>
    <metric>ajustement</metric>
  </experiment>
</experiments>
@#$#@#$#@
@#$#@#$#@
default
0.0
-0.2 0 0.0 1.0
0.0 1 1.0 0.0
0.2 0 0.0 1.0
link direction
true
0
Line -7500403 true 150 150 90 180
Line -7500403 true 150 150 210 180
@#$#@#$#@
1
@#$#@#$#@
