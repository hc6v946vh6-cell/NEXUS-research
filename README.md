# NEXUS — Six-Direction Spatial Dynamics Model

**Author / Autore:** NEXUS Research (pseudonym / pseudonimo)

**Status / Stato:** exploratory numerical prototype; not peer reviewed / prototipo numerico esplorativo, non sottoposto a revisione paritaria.

## Abstract

NEXUS explores a dynamical representation of movement using six nonnegative directional channels attached to three spatial axes. Opposite channels can maintain distinct activation histories. The resulting net force or velocity is computed by subtracting each opposite pair. A reconstructed bicycle kick inspired by the Cristiano Ronaldo goal against Juventus on 3 April 2018 serves as an illustrative case study. The model combines an assumed ground reaction force profile with ballistic motion under terrestrial gravity and previously reconstructed limb trajectories. It is not a measurement of the athlete's actual forces, nor evidence of additional physical spatial dimensions.

## Modello e metodo

I sei canali rappresentano i versi +X, −X, +Y, −Y, +Z, −Z. Ogni canale conserva una memoria temporale mediante un filtro esponenziale; nel test di stacco le costanti di tempo sono 0,012 s (crescita) e 0,020 s (decadimento). La forza netta è la differenza delle coppie opposte. Durante l'appoggio l'accelerazione è F/m − g lungo la verticale; durante il volo si usa una traiettoria balistica con g = 9,81 m/s². Il tempo di volo è stimato dalla prima intersezione della sagoma ricostruita con il terreno dopo 80 ms. La geometria degli arti non è generata da una dinamica muscoloscheletrica indipendente: è importata dalla ricostruzione preliminare e traslata rispetto al centro di massa.

Parametri ipotetici del caso centrale: massa corporea 79 kg, equipaggiamento asciutto 0,95 kg (scarpini 0,410 kg inclusi), acqua trattenuta 0,30 kg, totale 80,25 kg. Altezza nominale del soggetto: 1,85 m, già incorporata nella ricostruzione preliminare; non è un parametro variabile dello script. Durata della spinta 0,16 s. Le forze sono assunte, non misurate; lo script varia massa e intensità del profilo di forza. La distribuzione della massa dell'equipaggiamento e il vento non sono modellati esplicitamente.

## Risultati

Il file `NEXUS_stacco_scenari.csv` contiene sette scenari; `NEXUS_stacco_traiettorie.csv` contiene le rispettive traiettorie. Nel caso centrale, il tempo di volo calcolato è circa 0,643 s e l'altezza del piede all'istante nominale del tiro è circa 2,180 m. Il riferimento video preliminare era circa 0,65 s (incertezza indicativa 0,50–0,80 s); non è motion capture e la velocità della registrazione non è certificata. La quota di circa 2,21 m del piede era un riferimento esterno indicativo, non una misura riprodotta in questo archivio. I dati precedenti sono stati usati per calibrare la ricostruzione: il confronto non costituisce una previsione indipendente. Non si può attribuire ai risultati una precisione millimetrica o al millisecondo.

## Riproduzione

Python 3 con NumPy, pandas e SciPy:

```sh
python -m pip install -r requirements.txt
python NEXUS_stacco_massa.py
```

Lo script rigenera i due CSV dei risultati dal file di input `NEXUS_rincorsa_rovesciata_dati.csv`. Gli altri CSV documentano prove precedenti; i relativi simulatori completi non sono inclusi e tali prove non sono integralmente riproducibili da questo archivio. I vecchi tempi di volo erano basati su soglie di altezza, non su contatti fisici, e non sono comparabili direttamente ai risultati più recenti.

## Limiti e ipotesi da verificare

- Sei canali direzionali non equivalgono a sei dimensioni spaziali indipendenti. La posizione rimane tridimensionale; le memorie sono variabili di stato aggiuntive.
- Un modello 3D dotato delle medesime variabili interne può riprodurre le stesse equazioni. Occorre un confronto controllato con un modello alternativo e dati indipendenti.
- Mancano dati motion capture 3D, misure delle forze di reazione del terreno, dinamica muscolare, modello completo di contatto, conservazione verificata del momento angolare e misure delle condizioni atmosferiche.
- Le riprese originali e i fotogrammi non sono inclusi per ragioni di riservatezza e diritti sui filmati. Tutti i dati pubblicati sono dati di simulazione, non misure originali dell'atleta.
- Il codice è un prototipo sperimentale; l'accuratezza apparente non dimostra l'esistenza di dimensioni spaziali ulteriori.

## Riferimento pubblico

UEFA, [Ronaldo brilliance puts Madrid in charge against Juventus](https://www.uefa.com/uefachampionsleague/news/0244-0e9cc700ac91-9a60690bf9e1-1000--ronaldo-brilliance-puts-madrid-in-charge-against-juventus/), 3 aprile 2018. Il riferimento documenta l'evento, non convalida i parametri della simulazione.

Progetto sviluppato con assistenza di intelligenza artificiale. Nessuna affiliazione con UEFA, FIFA, Real Madrid, Juventus o Cristiano Ronaldo.
