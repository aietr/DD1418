# Resultat uppgift 3: Random Indexing

Seed: 0. Avstånd: cosine = 1 - cosinuslikhet.

## Baslinje (d=2000, 100 nollskilda = 5 %)

fönster=2+2, d=2000, nollskilda=100, normaliserat=nej, metrik=cosine — tid: 15 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | percy (0.021), hagrid (0.021), neville (0.028), snape (0.031) |
| ron | luna (0.025), hermione (0.025), ginny (0.031), tonks (0.036) |
| hermione | ron (0.025), luna (0.029), ginny (0.032), tonks (0.038) |
| gryffindor | slytherin (0.081), house (0.13), school (0.132), ravenclaw (0.133) |
| wand | hand (0.063), head (0.071), nose (0.073), fingers (0.087) |
| broom | broomstick (0.107), hand (0.128), chair (0.129), nose (0.132) |
| good | nice (0.061), quick (0.072), funny (0.077), quiet (0.098) |
| evil | old (0.142), now (0.148), dead (0.149), adventure (0.162) |
| red | green (0.107), white (0.119), blue (0.129), gray (0.135) |
| the | them (0.083), a (0.091), some (0.099), their (0.106) |

## Dim/gleshet: d=10, 1 nollskilt (5 % = 0,5, avrundat till 1)

fönster=2+2, d=10, nollskilda=1, normaliserat=nej, metrik=cosine — tid: 3 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | sighed (0.008), dobby (0.013), mumbled (0.013), magical (0.014) |
| ron | hermione (0.003), muttered (0.01), protested (0.012), bye (0.012) |
| hermione | ron (0.003), protested (0.01), bye (0.01), muttered (0.01) |
| gryffindor | ooooh (0.005), policy (0.029), scourgify (0.03), welfare (0.034) |
| wand | tankard (0.007), hand (0.012), spirits (0.012), wotcher (0.016) |
| broom | television (0.014), shivered (0.015), shove (0.017), gargantuan (0.027) |
| good | fox (0.034), package (0.035), note (0.036), boomslang (0.037) |
| evil | turban (0.03), implored (0.03), coulda (0.03), unknown (0.03) |
| red | pride (0.022), marietta (0.022), black (0.024), everard (0.024) |
| the | quirrell (0.043), sticking (0.046), release (0.052), sinistra (0.054) |

## Dim/gleshet: d=10, 5 nollskilda (50 %)

fönster=2+2, d=10, nollskilda=5, normaliserat=nej, metrik=cosine — tid: 3 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | groaned (0.015), karkaroff (0.02), griphook (0.026), percy (0.029) |
| ron | hagrid (0.024), karkaroff (0.026), gasped (0.03), groaned (0.033) |
| hermione | snorted (0.025), luna (0.03), ron (0.033), harry (0.035) |
| gryffindor | temperature (0.023), playing (0.037), cool (0.038), two (0.045) |
| wand | mouth (0.033), glistening (0.043), fingers (0.045), binoculars (0.046) |
| broom | reg (0.021), goodfornothing (0.029), er-my-nee (0.035), obliviator (0.039) |
| good | mudblood (0.039), well (0.044), voice (0.044), lovely (0.053) |
| evil | giggling (0.025), innocence (0.043), charlie (0.043), recovering (0.044) |
| red | gray (0.046), jabbing (0.046), imprisoned (0.053), selwyn (0.056) |
| the | weave (0.062), fear (0.066), goggling (0.066), gaping (0.067) |

## Dim/gleshet: d=10, 8 nollskilda (80 %)

fönster=2+2, d=10, nollskilda=8, normaliserat=nej, metrik=cosine — tid: 3 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | sirius (0.015), griphook (0.015), hagrid (0.016), dobby (0.018) |
| ron | violently (0.019), hermione (0.029), slughorn (0.03), impervius (0.032) |
| hermione | violently (0.023), luna (0.023), ron (0.029), dumbledore (0.032) |
| gryffindor | cresswell (0.028), necessary (0.034), ravenclaw (0.035), dinky (0.041) |
| wand | criminals (0.032), wand-tip (0.056), backside (0.061), mugs (0.064) |
| broom | murderous (0.034), badge (0.036), move (0.042), strained (0.042) |
| good | very (0.022), release (0.028), nice (0.03), come (0.032) |
| evil | examination (0.017), c-constant (0.037), candles (0.041), bodies (0.042) |
| red | hunched (0.035), wild (0.037), those (0.037), bloody (0.038) |
| the | general (0.031), them (0.033), breath (0.051), certain (0.062) |

## Dim/gleshet: d=100, 5 nollskilda (5 %)

fönster=2+2, d=100, nollskilda=5, normaliserat=nej, metrik=cosine — tid: 3 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | percy (0.019), hagrid (0.023), snape (0.027), dumbledore (0.031) |
| ron | hermione (0.021), luna (0.026), ginny (0.029), tonks (0.036) |
| hermione | ron (0.021), luna (0.027), ginny (0.033), tonks (0.033) |
| gryffindor | slytherin (0.051), ravenclaw (0.088), school (0.098), goblins (0.1) |
| wand | hand (0.044), head (0.046), nose (0.064), pocket (0.075) |
| broom | broomstick (0.101), nose (0.123), chair (0.127), hand (0.13) |
| good | nice (0.053), funny (0.054), quick (0.066), very (0.095) |
| evil | old (0.104), black (0.135), adventure (0.136), fang (0.147) |
| red | green (0.093), white (0.111), blue (0.133), yellow (0.134) |
| the | them (0.059), a (0.101), their (0.11), his (0.112) |

## Dim/gleshet: d=100, 50 nollskilda (50 %)

fönster=2+2, d=100, nollskilda=50, normaliserat=nej, metrik=cosine — tid: 3 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | neville (0.026), hagrid (0.027), percy (0.028), griphook (0.031) |
| ron | hermione (0.021), luna (0.027), tonks (0.031), ginny (0.033) |
| hermione | ron (0.021), luna (0.031), tonks (0.033), harry (0.035) |
| gryffindor | slytherin (0.07), ravenclaw (0.115), house (0.122), class (0.125) |
| wand | hand (0.046), nose (0.065), head (0.066), mouth (0.095) |
| broom | broomstick (0.109), chair (0.132), hand (0.14), skin (0.142) |
| good | nice (0.054), quick (0.073), funny (0.082), very (0.084) |
| evil | old (0.143), peeves (0.154), fang (0.155), wormtail (0.159) |
| red | blue (0.09), green (0.114), white (0.123), gold (0.128) |
| the | them (0.065), a (0.082), every (0.088), our (0.092) |

## Dim/gleshet: d=100, 80 nollskilda (80 %)

fönster=2+2, d=100, nollskilda=80, normaliserat=nej, metrik=cosine — tid: 3 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | percy (0.017), hagrid (0.02), neville (0.028), dumbledore (0.029) |
| ron | hermione (0.022), tonks (0.024), luna (0.025), ginny (0.026) |
| hermione | ron (0.022), luna (0.023), harry (0.029), ginny (0.03) |
| gryffindor | slytherin (0.073), day (0.116), house (0.119), first (0.119) |
| wand | head (0.062), hand (0.066), fingers (0.077), nose (0.082) |
| broom | broomstick (0.084), chair (0.101), hand (0.105), nose (0.113) |
| good | nice (0.068), quick (0.072), funny (0.079), quiet (0.088) |
| evil | dead (0.101), now (0.106), tonight (0.107), wood (0.115) |
| red | green (0.109), white (0.122), gray (0.14), scarlet (0.144) |
| the | them (0.09), instead (0.106), a (0.115), some (0.115) |

## Metrik: euclidean, ej normaliserat

fönster=2+2, d=2000, nollskilda=100, normaliserat=nej, metrik=euclidean — tid: 5 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | he (54430.737), it (79557.039), ron (84106.149), i (84128.916) |
| ron | hermione (13455.724), she (26233.231), dumbledore (31544.768), but (33669.893) |
| hermione | ron (13455.724), she (18787.4), dumbledore (23384.972), then (28286.719) |
| gryffindor | slytherin (1851.894), house (1907.63), fire (1973.08), class (2021.582) |
| wand | head (4555.391), eyes (4800.015), hand (5088.058), face (5376.101) |
| broom | broomstick (596.117), leg (618.991), quill (631.707), skin (662.726) |
| good | long (3637.719), after (3680.793), neville (3735.203), black (3742.341) |
| evil | unconscious (209.638), treasure (210.689), scowling (223.683), macnair (224.196) |
| red | green (736.637), white (765.482), gold (866.359), silver (907.407) |
| the | a (138995.182), his (149032.551), he (150822.358), and (151237.782) |

## Metrik: cosine, normaliserat

fönster=2+2, d=2000, nollskilda=100, normaliserat=ja, metrik=cosine — tid: 6 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | percy (0.021), hagrid (0.021), neville (0.028), snape (0.031) |
| ron | luna (0.025), hermione (0.025), ginny (0.031), tonks (0.036) |
| hermione | ron (0.025), luna (0.029), ginny (0.032), tonks (0.038) |
| gryffindor | slytherin (0.081), house (0.13), school (0.132), ravenclaw (0.133) |
| wand | hand (0.063), head (0.071), nose (0.073), fingers (0.087) |
| broom | broomstick (0.107), hand (0.128), chair (0.129), nose (0.132) |
| good | nice (0.061), quick (0.072), funny (0.077), quiet (0.098) |
| evil | old (0.142), now (0.148), dead (0.149), adventure (0.162) |
| red | green (0.107), white (0.119), blue (0.129), gray (0.135) |
| the | them (0.083), a (0.091), some (0.099), their (0.106) |

## Metrik: euclidean, normaliserat

fönster=2+2, d=2000, nollskilda=100, normaliserat=ja, metrik=euclidean — tid: 5 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | percy (0.204), hagrid (0.206), neville (0.239), snape (0.248) |
| ron | luna (0.223), hermione (0.224), ginny (0.247), tonks (0.269) |
| hermione | ron (0.224), luna (0.241), ginny (0.254), tonks (0.274) |
| gryffindor | slytherin (0.403), house (0.511), school (0.514), ravenclaw (0.515) |
| wand | hand (0.354), head (0.377), nose (0.382), fingers (0.418) |
| broom | broomstick (0.462), hand (0.507), chair (0.509), nose (0.515) |
| good | nice (0.348), quick (0.38), funny (0.393), quiet (0.443) |
| evil | old (0.532), now (0.544), dead (0.546), adventure (0.569) |
| red | green (0.463), white (0.488), blue (0.508), gray (0.519) |
| the | them (0.408), a (0.427), some (0.445), their (0.46) |

## Fönster 0+0

fönster=0+0, d=2000, nollskilda=100, normaliserat=nej, metrik=cosine — tid: 11 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | caw (1.0), raven (1.0), jab (1.0), overcrowded (1.0), cawed (1.0) |
| ron | caw (1.0), raven (1.0), jab (1.0), overcrowded (1.0), cawed (1.0) |
| hermione | caw (1.0), raven (1.0), jab (1.0), overcrowded (1.0), cawed (1.0) |
| gryffindor | caw (1.0), raven (1.0), jab (1.0), overcrowded (1.0), cawed (1.0) |
| wand | caw (1.0), raven (1.0), jab (1.0), overcrowded (1.0), cawed (1.0) |
| broom | caw (1.0), raven (1.0), jab (1.0), overcrowded (1.0), cawed (1.0) |
| good | caw (1.0), raven (1.0), jab (1.0), overcrowded (1.0), cawed (1.0) |
| evil | caw (1.0), raven (1.0), jab (1.0), overcrowded (1.0), cawed (1.0) |
| red | caw (1.0), raven (1.0), jab (1.0), overcrowded (1.0), cawed (1.0) |
| the | caw (1.0), raven (1.0), jab (1.0), overcrowded (1.0), cawed (1.0) |

## Fönster 3+3

fönster=3+3, d=2000, nollskilda=100, normaliserat=nej, metrik=cosine — tid: 18 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | hagrid (0.017), dumbledore (0.018), snape (0.021), neville (0.021) |
| ron | ginny (0.023), luna (0.029), hermione (0.029), hagrid (0.032) |
| hermione | ginny (0.026), ron (0.029), harry (0.032), luna (0.032) |
| gryffindor | slytherin (0.062), house (0.089), ravenclaw (0.096), school (0.1) |
| wand | head (0.053), hand (0.06), nose (0.065), eyes (0.073) |
| broom | broomstick (0.092), nose (0.123), hand (0.125), wand (0.128) |
| good | nice (0.051), quick (0.062), funny (0.067), mad (0.069) |
| evil | now (0.107), old (0.113), dead (0.12), then (0.125) |
| red | white (0.085), green (0.086), gray (0.101), bright (0.103) |
| the | them (0.037), a (0.049), instead (0.051), some (0.057) |

## Fönster 10+10

fönster=10+10, d=2000, nollskilda=100, normaliserat=nej, metrik=cosine — tid: 32 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | snape (0.009), dumbledore (0.011), malfoy (0.011), neville (0.011) |
| ron | hagrid (0.011), hermione (0.012), neville (0.012), ginny (0.013) |
| hermione | ginny (0.011), ron (0.012), luna (0.016), loudly (0.017) |
| gryffindor | slytherin (0.017), by (0.023), house (0.024), two (0.025) |
| wand | hand (0.01), head (0.012), face (0.019), eyes (0.02) |
| broom | broomstick (0.032), head (0.034), with (0.037), hand (0.037) |
| good | nice (0.014), here (0.017), no (0.017), dumbledore (0.017) |
| evil | now (0.048), a (0.05), an (0.051), old (0.051) |
| red | black (0.023), with (0.025), white (0.026), a (0.029) |
| the | them (0.007), a (0.011), one (0.011), every (0.011) |

## Fönster 0+3 (bara höger)

fönster=0+3, d=2000, nollskilda=100, normaliserat=nej, metrik=cosine — tid: 15 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | weasley (0.033), hagrid (0.038), hermione (0.039), dumbledore (0.04) |
| ron | ginny (0.052), hermione (0.06), weasley (0.061), tonks (0.064) |
| hermione | mcgonagall (0.018), weasley (0.019), lupin (0.021), george (0.03) |
| gryffindor | slytherin (0.089), ravenclaw (0.118), hufflepuff (0.135), house (0.147) |
| wand | bed (0.051), feet (0.055), hand (0.06), fire (0.061) |
| broom | life (0.068), him (0.072), office (0.077), fire (0.077) |
| good | right (0.044), here (0.047), sorry (0.055), luck (0.058) |
| evil | year (0.084), tonight (0.087), magic (0.093), indeed (0.095) |
| red | green (0.123), white (0.146), pale (0.151), black (0.157) |
| the | a (0.068), another (0.069), direction (0.072), instead (0.072) |

## Fönster 3+0 (bara vänster)

fönster=3+0, d=2000, nollskilda=100, normaliserat=nej, metrik=cosine — tid: 17 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | professor (0.015), hagrid (0.018), mr. (0.018), snape (0.021) |
| ron | fred (0.021), hagrid (0.028), mr. (0.028), mrs. (0.031) |
| hermione | ron (0.043), mrs. (0.044), luna (0.052), ginny (0.052) |
| gryffindor | slytherin (0.078), order (0.093), quidditch (0.094), death (0.094) |
| wand | head (0.074), nose (0.09), hand (0.096), mouth (0.1) |
| broom | broomstick (0.174), nimbus (0.184), trunk (0.194), wand (0.194) |
| good | nice (0.052), brilliant (0.099), lovely (0.12), quick (0.122) |
| evil | old (0.191), enormous (0.241), ugly (0.245), that (0.257) |
| red | white (0.115), green (0.119), scarlet (0.126), silver (0.132) |
| the | his (0.06), their (0.089), every (0.091), its (0.096) |

## Fönster 0+10 (bara höger)

fönster=0+10, d=2000, nollskilda=100, normaliserat=nej, metrik=cosine — tid: 22 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | snape (0.014), still (0.015), malfoy (0.016), head (0.017) |
| ron | weasley (0.02), hermione (0.022), harry (0.024), george (0.024) |
| hermione | mcgonagall (0.013), weasley (0.013), ginny (0.016), luna (0.016) |
| gryffindor | slytherin (0.03), house (0.037), morning (0.04), now (0.04) |
| wand | hand (0.016), open (0.022), fire (0.022), bed (0.023) |
| broom | office (0.031), him (0.037), life (0.037), wand (0.037) |
| good | right (0.013), here (0.016), no (0.018), potter (0.025) |
| evil | good (0.061), year (0.063), right (0.064), work (0.065) |
| red | air (0.038), black (0.038), hair (0.039), table (0.039) |
| the | a (0.012), room (0.013), two (0.016), one (0.017) |

## Fönster 10+0 (bara vänster)

fönster=10+0, d=2000, nollskilda=100, normaliserat=nej, metrik=cosine — tid: 22 s

| Ord | Närmaste grannar (avstånd) |
|---|---|
| harry | professor (0.009), mr. (0.01), snape (0.013), hagrid (0.013) |
| ron | fred (0.013), hermione (0.015), mr. (0.016), mrs. (0.016) |
| hermione | ron (0.015), ginny (0.02), fred (0.022), mrs. (0.023) |
| gryffindor | slytherin (0.024), next (0.03), first (0.031), death (0.033) |
| wand | head (0.025), hand (0.028), heart (0.038), hands (0.042) |
| broom | broomstick (0.07), body (0.09), bed (0.09), head (0.09) |
| good | funny (0.026), nice (0.027), big (0.034), bad (0.04) |
| evil | old (0.085), in (0.098), an (0.099), most (0.102) |
| red | black (0.038), across (0.039), over (0.042), from (0.042) |
| the | every (0.014), on (0.016), in (0.017), a (0.019) |

