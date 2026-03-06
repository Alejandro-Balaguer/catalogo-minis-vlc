import streamlit as st
import pandas as pd
import re
import urllib.parse
import base64
import os

st.set_page_config(page_title="Catálogo 3D", page_icon="image_9.png", layout="wide")

st.markdown('<div id="inicio"></div>', unsafe_allow_html=True)

if 'carrito' not in st.session_state:
    st.session_state.carrito = {}

def get_image_base64(path):
    try:
        with open(path, "rb") as image_file:
            encoded = base64.b64encode(image_file.read()).decode()
        return f"data:image/png;base64,{encoded}"
    except FileNotFoundError:
        return None

logo_path = "image_9.png" 
logo_base64 = get_image_base64(logo_path)

if logo_base64:
    st.markdown(
        f"""
        <div style="display: flex; align-items: center; gap: 15px;">
            <img src="{logo_base64}" alt="Logo" style="height: 60px; width: auto;">
            <h1 style="margin: 0;">Catálogo de Miniaturas 3D a la Carta</h1>
        </div>
        """,
        unsafe_allow_html=True
    )
else:
    st.title("🐉 Catálogo de Miniaturas 3D a la Carta")

st.markdown("Busca el modelo o monstruo que necesites para tus partidas de D&D.")

# =========================================================
# --- ¡PEGA TU LISTA COMPLETA DE MONSTRUOS AQUÍ DENTRO! ---
# =========================================================
MONSTERS_INPUT = """
Generic / Others
Demogorgon
A-mi-kuk
Aalpamac
Aarakocra
Aartuk Elder
Aartuk Priest
Aartuk Warrior
Aatxe
Aaztar-ghola
Abbanith Giant
Aberrant Zealot
Abhorrent Overlord
Abjurer
Abjurer Wizard
Aboleth
Aboleth Spawn
Aboleth, Nihileth
Abominable Beauty
Abominable Yeti
Abyssal Custodian
Abyssal Wretch
Abyssal Chicken
Accursed Defiler
Acererak
Achaeierai
Acid Ant
Acolyte
Adherer
Adolescent Dark Young
Adranach
Adult Amethyst Dragon
Adult Bhole
Adult Black Dragon
Adult Blue Dracolich
Adult Blue Dragon
Adult Boreal Dragon
Adult Brass Dragon
Adult Bronze Dragon
Adult Cave Dragon
Adult Copper Dragon
Adult Crystal Dragon
Adult Dark Young
Adult Deep Dragon
Adult Emerald Dragon
Adult Faerie Dragon
Adult Flame Dragon
Adult Gold Dragon
Adult Green Dragon
Adult Imperial Dragon
Adult Kruthik
Adult Light Dragon
Adult Lunar Dragon
Adult Mithral Dragon
Adult Moonstone Dragon
Adult Oblex
Adult Oblex
Adult Phoenix
Adult Red Dragon
Adult Rime Worm
Adult Sapphire Dragon
Adult Sea Dragon
Adult Silver Dragon
Adult Solar Dragon
Adult Time Dragon
Adult Topaz Dragon
Adult Void Dragon
Adult Wasteland Dragon
Adult White Dragon
Adult Wind Dragon
Aeorian Absorber
Aeorian Nullifier
Aeorian Reverser
Aerial Servant
Aerisi Kalinoth
Aerisi Kalinoth (with Lair Actions)
Aerosaur
Agdon Longscarf
Agnibarra
Ahmaergo
Ahu-Nixta
Ahu-Nixta Cataphract
Ahu-Nixta Drudge
Ahuizotl
Air Elemental
Air Elemental Myrmidon
Air Elemental Myrmidon
Akaasit
Akhlut
Akroan Hoplite
Al-Aeshma
Ala
Alabaster Tree
Albino Death Weasel
Albino Dwarf Warrior
Alchemical Apprentice
Alchemical Golem
Alchemical Skunk
Alchemist Archer
Aldani 
Alehouse Drake
Algoid
Algorith
Alhoon
Alhoon
Alkilith
Alkilith
Alkonost
Alligator
Alligator Turtle
Allip
Allip
Alliumite
Allosaurus
Almiraj
Alnaar
Alp
Alpha Fish
Alpha Yek
Alseid
Alseid
Alseid Grovekeeper
Alsikaya, The Screeching Mother of Volcanoes
Altar Flame Golem
Altisaur
Alustriel Silverhand
Alynn
Alyxian Aboleth
Alyxian the Absolved
Alyxian the Callous
Alyxian the Dispossessed
Alyxian the Tormented
Amber Ooze
Amble
Ambush Drake
Amethyst Dragon Wyrmling
Amidor the Dandelion
Ammalia Cassalanter
Ammut
Amnizu
Amnizu
Amphiptere
Amphisbaena
Amphoron of Yothri Juggernaut
Amphoron of Yothri Warrior
Amphoron of Yothri Worker
Anarch
Ancient Amethyst Dragon
Ancient Black Dragon
Ancient Blue Dragon
Ancient Boreal Dragon
Ancient Brass Dragon
Ancient Bronze Dragon
Ancient Chronomancer
Ancient Copper Dragon
Ancient Crystal Dragon
Ancient Deep Crow
Ancient Deep Dragon
Ancient Dragon Turtle
Ancient Emerald Dragon
Ancient Flame Dragon
Ancient Gold Dragon
Ancient Green Dragon
Ancient Imperial Dragon
Ancient Light Dragon
Ancient Lunar Dragon
Ancient Mandriano
Ancient Mithral Dragon
Ancient Moonstone Dragon
Ancient Red Dragon
Ancient Sapphire Dragon
Ancient Sea Dragon
Ancient Sea Serpent
Ancient Silver Dragon
Ancient Solar Dragon
Ancient Time Dragon
Ancient Titan
Ancient Topaz Dragon
Ancient Void Dragon
Ancient Wasteland Dragon
Ancient White Dragon
Ancient Wind Dragon
Andir Valmakos
Andras
Andrenjinyi
Android
Androsphinx
Angatra
Angel of Judgement
Angelic Enforcer
Angler Worm
Angry Sorrowsworn
Anhkolox
Animated Armor
Animated Bearskin Rug
Animated Breath
Animated Broom
Animated Chained Library
Animated Object
Animated Table
Aniwye
Ankheg
Ankou Soul Herald
Ankou Soul Seeker
Ankylosaurus
Ankylosaurus Zombie
Annis Hag
Annis Hag
Anophiloi
Ant Lion
Anubian
Anvilwrought Raptor
Anzu
Apau Perape
Apaxrusl
Ape
Aphemia
Apprentice Wizard
Apprentice Wizard
Arachnid Queen
Arachnocrat
Archidevil
Aranea
Arasta
Arbeyach
Arborcyte
Arboreal Grappler
Arcamag
Arcanaloth
Arcanamite
Arcanaphage
Arcane Guardian
Arcanoplasm
Archaeopteryx
Archaic
Archdruid
Archdruid
Archduke Zariel of Avernus
Archer
Archer
Archer
Archlich
Archmage
Archon of Falling Stars
Archon of Redemption
Archon of the Triumvirate
Arclight Phoenix
Aribeth de Tylmarande
Aridni
Armanite
Armanite
Armed Skeleton
Armor Sliver
Armory Golem
Arrant Quill
Art Elemental Mascot
Artificer of Yothri
Artus Cimber
Asanbosam
Ascomoid
Ash Drake
Ash Phoenix
Ashari Firetamer
Ashari Skydancer
Ashari Stoneguard
Ashari Waverider
Ashen Custodian
Ashen Rider
Aspect of Bahamut
Aspect of Tiamat
Aspect of Gods
Assassin
Assassin Bug
Assassin Bug
Assassin Vine
Astral Blight
Astral Devourer
Astral Dreadnought
Astral Dreadnought
Astral Elf Aristocrat
Astral Elf Commander
Astral Elf Honor Guard
Astral Elf Star Priest
Astral Elf Warrior
Astral Moth
Astral Shark
Astral Snapper
Astri
Astropal
Athar Null
Atterroppe
August Rooster
Aurak Draconian
Aurelia
Auril (First Form)
Auril (Second Form)
Auril (Third Form)
Aurochs
Aurora Horribilis
Aurumach Rilmani
Aurumvorax
Aurumvorax
Aurumvorax Den Leader
Auspicia Dran
Autognome
Automata
Autumn Eladrin
Autumn Eladrin
Avalanche Screamer
Avarice
Avassh
Avatar of Atlach-Nacha
Avatar of Bokrug
Avatar of Boreas
Avatar of Byatis
Avatar of Chaugnar Faugn
Avatar of Shoth
Avatar of Tsathoggua
Avatar of Yig
Aviere
Avoral Guardinal
Avulzor
Awakened Shrub
Awakened Tree
Awakened Zurkhwood
Axe Beak
Ayik Ur
Ayo Jabe (Tier 1)
Ayo Jabe (Tier 2)
Ayo Jabe (Tier 3)
Azbara Jos
Azeban
Azer
Azi Dahaka
Azure Enchanter
Azure Mind Sculptor
Azza Gremlin
B'rohg
Baalzebul
Baaz Draconian
Baba Lysaga
Baba Lysaga's Creeping Hut
Baba Yaga
Baba Yaga’s Horsemen, Base
Babau
Babau
Baboon
Baby Tanglewyrm
Badger
Bael
Bael
Baernaloth
Bag Jelly
Bagiennik
Bak Mei
Bakunawa
Balhannoth
Baliri
Balloon Spider
Balor
Banderbobb
Banderhobb
Bandit
Bandit Captain
Bandit Lord
Baneling
Banshee
Baphomet
Baphomet
Bar Brawl
Barbatos
Barbed Devil
Bard
Bard
Barghest
Barghest
Bariaur Wanderer
Barkburr
Barlgura
Barnibus Blastwind
Barometz
Barong
Barovian Witch
Barrowghast
Basilisk
Bastet Temple Cat
Bastian Thermandar
Bat
Bat King
Bathael, the Exiled Lord
Bathhouse Drake
Battle Mage
Battleforce Angel
Bavlorna Blightstraw
Bearded Devil
Bearfolk
Bearfolk Chieftan
Bearing Golem
Bearmit Crab
Beast of Ill Omen
Bebilith
Befouled Weird
Beggar Ghoul
Behemoth, Terror of the Earth
Behir
Beholder
Beholder (in lair)
Beholder Dragon
Beholder Zombie
Behtu
Belashyrra
Beledros Witherbloom
Beli
Bellowing Tanglewyrm
Belphegor, Hell's Inventor
Berbalang
Berchta
Bereginyas
Berserker
Berstuc
Bhaal, Ravager
Bhaal, Slayer
Bheur Hag
Bheur Hag
Bhole Hatchling
Biclops
Bilby
Bilwis
Biomancer
Bjornhild Solvigsdottir
Black Abishai
Black Abishai
Black Bear
Black Crier
Black Dracolisk
Black Dragon Wyrmling
Black Earth Guard
Black Earth Priest
Black Guantlet of Bane
Black Knight
Black Knight Commander
Black Pudding
Black Rose Bearer
Black Sun orc
Black Sun Priestess
Black Viper
Blackguard
Blackguard
Blade Lieutenant
Blade Scout
Blagothkus
Blazebear
Bleak Cabal Void Soother
Bleakheart
Blemmyes
Blessed Berserker
Blindhelm
Blink Dog
Blistercoil Weird
Bloated Ghoul
Blood Drinker Vampire
Blood Elemental
Blood Giant
Blood Hag
Blood Hawk
Blood Hunter
Blood Imp
Blood Mage
Blood Ooze
Blood Ooze
Blood Orchid
Blood Orchid Grand Savant
Blood Orchid Savant
Blood Pudding
Blood Witch
Blood Zombie
Blood-Toll Harpy
Bloodbeast
Bloodfray Giant
Bloodsapper
Bloodstone Sentinel
Bloodsuckle
Bloody Bones
Bloody Bones
Bloom Hydra
Blue Abishai
Blue Abishai
Blue Dracolisk
Blue Dragon Wyrmling
Blue Elf
Blue Slaad
Boalisk
Boar
Bodak
Bodak
Bodhi Irenicus
Bodytaker Plant
Bog Troll
Boggle
Boggle
Boloti
Bone Cobbler
Bone Collective
Bone Colossus
Bone Crab
Bone Devil
Bone Golem
Bone Golem
Bone Knight
Bone Naga
Bone Roc
Bone Swarm
Boneclaw
Boneclaw
Boneless
Bonepowder Ghoul
Boneshard Wraith
Bonespitter
Bonesucker
Bookkeeper
Boomer
Boot Grabber
Borborygmos
Borea's Chosen
Boreal Dragon Wyrmling
Borivik Windheim
Borsin (Ape Centaur)
Borthak
Bouda
Bozak Draconian
Brachyura Shambler
Brackish Trudge
Brahma Lutter
Brain Hood
Brain in a Jar
Brains in Iron
Brass Dragon Wyrmling
Brass Man
Braxat
Bridesmaid of Zuggtmoy
Bridge Troll
Brigganock
Brimstone Locusthound
Brine Sea Serpent
Bristled Moorbounder
Brontosaurus
Brontotherium
Bronze Dragon Wyrmling
Bronze Golem
Bronze Sable
Bronze Scout
Brood Butcher
Brood Monitor
Brood Sliver
Broodiken
Broodmother of Leng
Broom of Animated Attack
Brother Ox
Brown Bear
Brown Scavver
Brume
Bucca
Bugbear
Bugbear Chief
Bukavac
Bulbous Violet
Bulette
Bulezau
Bulezau
Bull
Bullywug
Bullywug Croaker
Bullywug Knight
Bullywug Royal
Bullywug Shaman
Buraq
Burning Dervish
Burning Skeleton
Burnished Hart
Burrowling
Burrowshark
Butatsch
Byakhee
Cackler
Cackling Skeleton
Cactid
Cacus Giant
Cadaver
Cadaver Collector
Cadaver Lord
Cadaver Sprite
Cairnwight
Cambion
Cambium
Camel
Camlash
Campestri
Canoloth
Canoloth
Canopic Golem
Capra Demon
Captain Othelstan
Caradoc
Carbuncle
Carbuncle
Carnivorous Ship
Carnivorous Sod
Carrier Mosquito
Carrion Beetle
Carrion Crawler
Carrion Stalker
Carrionette
Carytid Column
Cat
Category 1 Krasis
Category 2 Krasis
Category 3 Krasis
Caterprism
Catoblepas
Catoblepas
Catoblepas
Cats of Ulthar
Catscratch
Cauldronborn
Caustic Crawler
Cavalry Scout
Cave Cricket
Cave Dragon Wyrmling
Cave Drake
Cave Eel
Cave Fisher
Cave Fisher
Cave Fisher
Cave Giant
Cave Giant Shaman
Cave Goat
Cave Leech
Cavefish Zombie
Cavelight Moss
Ceaseless Discharge
Centaur
Centaur Chieftan
Centaur Mummy
Centaur Skeleton
Ceratops
Cerebral Stalker
Chain Devil
Chain Worm
Chained Angel
Chainer Geist
Chamaelean
Chamberlain of Zuggtmoy
Chameleon Hydra
Champion
Champion
Champion of Gorm
Champion of Madarua
Champion of Ravens
Champion of Usamigaras
Chamrosh
Changeling
Chaos Knight
Chaos Quadrapod
Chaos-Spawn Goblin
Chardalyn Berserker
Chardalyn Dragon
Charmayne Daymore
Charnel Whisperer
Chasme
Chatterlome
Chelicerae
Chemosh, Demon Lord of Conquest
Chernomoi
Cherufe
Child of the Briar
Child of Yggdrasil
Chill Haunt
Chimera
Chimeric Phantom
Chitine
Chittr'k'k, Demon Lord of Rats
Choker
Choker
Choldrith
Choldrith
Chort
Chromatic Greatwyrm
Chronalmental
Chronomatic Enhancer
Chuhaister
Chupacabra
Chupacabra
Chupacabra
Church Grim
Churr
Chuul
Chuul Spore Servant
Chwinga
Chwinga Astronaut
Cikavak
Cimota
Cimota Guardian
Cinder Hulk
Cinderslag Elemental
Cipactli
Citadel Spider
City Watch Captain
Clacking Skeleton
Clamor
Clapperclaw the Scarecrow
Clasp Cutthroat
Clasp Enforcer
Claw of Sha'argon
Clawfoot
Clay Golem
Cleric of the Brew
Cloaker
Cloaker Mutate
Clockwork Abomination
Clockwork Archon
Clockwork Assassin
Clockwork Beetle
Clockwork Beetle Swarm
Clockwork Bronze Scout
Clockwork Defender
Clockwork Dragon
Clockwork Dragon
Clockwork Hound
Clockwork Huntsman
Clockwork Iron Cobra
Clockwork Kraken
Clockwork Leech
Clockwork Mantis
Clockwork Myrmidon
Clockwork Oaken Bolter
Clockwork Observer
Clockwork Pest
Clockwork Servant
Clockwork Soldier
Clockwork Stone Defender
Clockwork Tiger
Clockwork Watchman
Clockwork Weaving Spider
Cloud Giant
Cloud Giant Destiny Gambler
Cloud Giant Ghost
Cloud Giant of Evil Air
Cloud Giant Smiling One
Cloud Giant Smiling One
Clurichaun
Cobalt Golem
Cobbleswarm
Cobra Flower
Cockatrice
Coffer Corpse
Cogwork Archivist
Cold Snap Spirit
Coldlight Walker
Collais
Colossus of Akros
Colour out of Space
Combat Robot
Commander of Horn and Gold
Commoner
Compsognathus
Conclave Dryad
Conjoined Queen
Conjurer
Conjurer Wizard
Conquest
Constrictor Snake
Constructed Commoner
Control Drone
Cooshee
Copper Dragon Wyrmling
Coral Drake
Core Spawn Crawler
Core Spawn Emissary
Core Spawn Seer
Core Spawn Worm
Cornelius Watson
Corpse Flower
Corpse Flower
Corpse Mound
Corpse Rook
Corpse Thief
Corpse Worm
Corpsespinner
Corpsespun
Corrupted Avatar of Lurue
Corrupted Giant Shark
Corrupted Ogre Chieftain
Corrupted Pixie
Corrupting Ooze
Corruptor
Cosmic Horror
Couatl
Counterflux Blastseeker
Coven Horror
Cow
Crab
Crab Folk
Crabman
Cradle of the Cloud Scion
Cradle of the Fire Scion
Cradle of the Frost Scion
Cradle of the Hill Scion
Cradle of the Stone Scion
Cradle of the Storm Scion
Crag Cat
Cranium Rat
Cranium Rat
Cranium Rat Squeaker
Cranium Rat Squeaker Swarm
Crater Drake
Crawling Claw
Creepy Doll
Crimson Basilisk
Crimson Drake
Crimson Mist
Crimson Mist
Crimson Shambler
Crinaea
Criosphinx
Crockek'toeck
Crocodile
Crocotta
Crowlock
Cruorbat
Cruorgheist
Cruorhulk
Crushing Wave Priest
Crushing Wave Reaver
Cryoceros
Cryonax
Crypt Lurker
Crypt Spider
Crypt Thing
Crystal Dragon Wyrmling
Crystal Elemental
Crystalline Devil
Crystalline Dragon
Crystalline Monolith
Crystalline Sliver
Cthurkey
Cueyatl
Cueyatl Moon Priest
Cueyatl Sea Priest
Cueyatl Warrior
Culicoid
Cult Fanatic
Cult Killer
Cult Mastermind
Cultist
Cuprilach Rilmani
Curse of Strahdmotronic Blastseeker
Cursed oak
Cyclops
Cyclops Stormcaller
Dabus
Daemogoth
Daemogoth Titant
Dagon
Dagryn
Dancing Foliage
Dao
Darakhul
Darakhul Captain
Darakhul High Priestess
Darakhul Shadowmancer
Darakhul Spy
Darien
Dark Creeper
Dark Eye
Dark Father
Dark Servant
Dark Stalker
Dark Tide Knight
Dark Triton
Dark Voice
Darkling
Darkling
Darkling Elder
Darkling Elder
Darkmantle
Darkweaver
Darkwraith
Darnoc
Dau
Daughter of Sub-Niggurath
Davil Starson
De Ogen
Deadbark Dryad
Death
Death Barque
Death Butterfly Swarm
Death Butterfly Swarm, Greater
Death Dog
Death Embrace
Death Giant Reaper
Death Giant Shrouded One
Death Kiss
Death Kiss
Death Knight
Death Shroud Golem
Death Slaad
Death Speaker
Death Tyrant
Death Tyrant (in lair)
Death Vulture
Death Widow
Death Worm
Death's Head
Death's Head of Bhaal
Deathcap Myconid
Deathcrest Ape
Deathless Wizard
Deathlock
Deathlock
Deathlock Mastermind
Deathlock Mastermind
Deathlock Wight
Deathlock Wight
Deathpact Angel
Deathsworn
Deathweaver
Deathwisp
Deathwolf
Decapus
Decapus
Decaton Modron
Deep Crow
Deep Dragon Wyrmling
Deep Drake
Deep Hunter Sea Serpent
Deep One
Deep One
Deep One
Deep One Archimandrite
Deep One Bishop
Deep One Hybrid Cultist
Deep One Hybrid Priest
Deep One Scion Priest of Cthulhu
Deep Rothe
Deep Scion
Deep Scion
Deep Spider
Deep Troll
Deep Troll
Deer
Degenerate Titan
Degloth
Degmadu
Deinonychus
Demilich
Demilich (in lair)
Demodand, Farastu
Demodand, Kelubar
Demodand, Shator
Demogorgon
Demogorgon
Demon Lord
Demon Lord of Apes, Mechuiti
Demon Lord of Bats and Fire Camazotz
Demon Lord of Cockroaches Akyishigal
Demon Lord of Night Alquam
Demon Lord of the Devouring Worm Qorgeth
Demonfeed Spider
Demonfeed Spiderling
Demonic Knight
Demos Magen
Denizen of Leng
Derendian Moth Abomination
Dermot Wurder (Tier 1)
Dermot Wurder (Tier 2)
Dermot Wurder (Tier 3)
Derro
Derro
Derro Apprentice
Derro Explorer
Derro Fetal Savant
Derro Guard
Derro Raider
Derro Savant
Derro Savant
Derro Servant
Derro Shadow Antipaladin
Derro Shadowseeker
Desert Giant
Desert Troll
Despair
Deva
Devil Bough
Devil Shark
Devilbound Gnomish Prince
Devkarin Lich
Devourer
Dhampir
Dhampir Commander
Dhergoloth
Dhergoloth
Dhole Adult
Dhole Hatchling
Dimenshional Shambler
Dimensional Shambler
Dimetrodon
Diminution Drake
Dipsa
Dire Anglerfish
Dire Corby
Dire Corby
Dire Troll
Dire Wolf
Dirt-Under-Nails
Displacer Beast
Displacer Beast Kitten
Dissimortuum
Diviner
Diviner Wizard
Djinni
Dogmole
Dogmole Juggernaut
Dohwar
Dolgaunt
Dolgrim
Dolphin
Dolphin Delighter
Domovoi
Donaar Blit'zen
Doom Golem
Doombat
Doomguard Doom Lord
Doomguard Rot Blade
Doomspeaker
Doomwake Giant
Doppelganger
Doppelrat
Dorreq
Doty X
Dracoform Eremite Symbiont
Dracoform-Bound Eremite
Dracohydra
Draconian Dreadnought
Draconian Footsoldier
Draconian Infiltrator
Draconian Mage
Draconian Mastermind
Draconic Amalgam
Draconic Shard
Dracotaur
Draegloth
Draegloth
Draegloth
Draft Horse
Dragon Army Dragonnel
Dragon Army Officer
Dragon Army Soldier
Dragon Blessed
Dragon Chosen
Dragon Eel
Dragon Speaker
Dragon Tortoise
Dragon Turtle
Dragon Turtle Wyrmling
Dragonbait
Dragonblood Ooze
Dragonbone Golem
Dragonborn of Bahamut
Dragonborn of Sardior
Dragonborn of Tiamat
Dragonclaw
Dragonfang
Dragonflesh Abomination
Dragonflesh Golem
Dragonflesh Grafter
Dragonleaf Tree
Dragonnel
Dragonslayer Ornstein
Dragonsoul
Dragonwing
Drakon
Dralmorrer Borngray
Drannin Splithelm
Dread Doppelganger
Dread Walker Excavator
Dread Warrior
Dream Eater
Dream Eater
Dream Squire
Dream Wraith
Dreamlands Cat
Dreamlands Cat, Saturnian
Dreamlands Cat, Uranian
Drelnza
Dretch
Drider
Droki
Droth
Drow
Drow Arachnomancer
Drow Arachnomancer
Drow Elite Warrior
Drow Favored Consort
Drow Favored Consort
Drow Gunslinger
Drow House Captain
Drow House Captain
Drow Inquisitor
Drow Inquisitor
Drow Mage
Drow Matron Mother
Drow Matron Mother
Drow Mech
Drow Priestess of Lolth
Drow Shadowblade
Drow Shadowblade
Drow Spore Servant
Drowned Ascetic
Drowned Assassin
Drowned Blade
Drowned Maiden
Drowned Master
Druid
Druid of the Old Ways
Dryad
Du'ulora Quori
Dualist Shadow Fey Elves
Duergar
Duergar Darkhaft
Duergar Despot
Duergar Despot
Duergar Hammerer
Duergar Hammerer
Duergar Kavalrachni
Duergar Keeper Of The Flame
Duergar Mind Master
Duergar Screamer
Duergar Screamer
Duergar Soulblade
Duergar Soulblade
Duergar Spore Servant
Duergar Spy
Duergar Stone Guard
Duergar Stone Guard
Duergar Warlord
Duergar Warlord
Duergar Xarrorn
Duergar Xarrorn
Dullahan
Dullahan
Dune Mimic
Duodrone
Durnan
Dusk Hag
Duskdale Wurm
Duskdale Wurm
Duskthorn Dryad
Dust Digger
Dust Goblin
Dust Goblin Cheiftan
Dust Hulk
Dust Mephit
Dvarapala
Dwarf Skeleton
Dwarven Ringmage
Dwarven Worker
Dybbuk
Dybbuk
Dyrrn
Dzaan's Simulacrum
Eagle
Eala
Earth Elemental
Earth Elemental Myrmidon
Earth Elemental Myrmidon
Eater of Dust
Eater of Hope
Eater of Knowledge
Eblis
Eblis
Echo
Echo of Demogorgon
Ecstatic Bloom
Ectoplasm
Edimmu
Edjet
Edjet Initiate
Edwin Odesseiron
Eel Hound
Efreeti
Egg Hunter Adult
Egg Hunter Hatchling
Egret Harpy
Eidolon
Einherjar
Elder Brain
Elder Brain
Elder Brain Dragon
Elder Ghost Boar
Elder Oblex
Elder Oblex
Elder Shadow Drake
Elder Tempest
Elder Thing
Eldrazi Scion
Eldritch Ooze
Eleinomae
Elemental Locus
Elementalist
Elephant
Elfmarked Human
Elise
Elite Kobold
Elizar Dryflagon
Elk
Elkhorn
Elophar
Elusa Hound
Elvish Veteran Archer
Ember Roc
Emerald Dragon Wyrmling
Emerald Eye
Emerald Order Cult Leader
Emperor Ghoul
Emperor's Hyena
Empty Cloak
Empusa
Empyrean
Emrakul, The Aeons Torn
Encephalon Cluster
Encephalon Gemmule
Encephalon Gorger
Enchanter
Enchanter
Enchanter Wizard
Enchantress Shadow Fey Elves
Endelyn Moongrave
Enhanced Medusa
Envoker
Eo Ashmajiir
Eonic Drifter
Eonic Savant
Equinal Guardinal
Eremite
Eremite Symbiont
Erina Defender
Erina Scrounger
Erinyes
Esthetic
Etali, Primal Storm
Eternal Flame Guardian
Eternal Flame Priest
Ettercap
Ettin
Ettin Ceremorph
Evil Doll
Evil Mage
Evoker
Evoker Wizard
Execrable Shrub
Executioner Smough
Expeditious Messenger
Exploding Toad
Eye Golem
Eye Monger
Eye of Fear and Flame
Eye of the Gods
Eye of the Watcher
Eyedrake
Ezmerelda d'Avenir
Fabricator
Faceless Wanderer
Faerl
Faldorn the Heirophant
Fallen Angel
False Lich
Falsifier Fog
Famine
Fane Spirit
Fang of the Great Wolf
Fanged Sea Serpent
Far Darrig
Far Dorocha
Far Wanderer
Farastu Demodand
Fastieth
Fate Eater
Fated Shaker
Father Dagon
Father Dagon
Fathomer
Favored One of Nyarlathotep
Fear
Fear Guard
Fear Liath
Fear Smith (Fiarsídhe)
Feathergale Knight
Felid Dragon
Felidar
Felidar
Fellforged
Female Steeder
Fen Witch
Fennec Fox
Fensir Devourer
Fensir Skirmisher
Feral Ashenwight
Feral Undead Cat
Fern Lizard
Ferrymach Rilmani
Fetch
Fext
Fey Drake
Fey Lord of the Hunt
Fey Lord, Bear King
Fey Lord, Moonlit King
Fey Lord, River King
Fey Queen of Night and Magic
Fey Queen of Witches
Fey Revenant
Fey Snow Queen
Feyote
Feyr
Feyward Tree
Fhenimore (Kraken Priest Variant)
Fidele Angel
Fiendish Auger
Fiendish Flesh Golem
Fierstjerren
Firbolg Primeval Warden
Firbolg Wanderer
Fire Dancer Swarm
Fire Drake
Fire Elemental
Fire Elemental Myrmidon
Fire Elemental Myrmidon
Fire Giant
Fire Giant Dreadnought
Fire Giant Dreadnought
Fire Giant Forgecaller
Fire Giant of Evil Fire
Fire Hellion
Fire Imp
Fire Snake
Fire Vampire
Fire-Infused Water Elemental
Firebird
Firefist
Firegaunt
Firegeist
Firemane Angel
Firenewt Giant Strider
Firenewt Warlock of Imix
Firenewt Warlock of Imix
Firenewt Warrior
Firenewt Warrior
First-Year Student
First-Year Student
Fist of Bane
Five Spire Initiate
Flab Giant
Flabbergast
Flagstone Golem
Flail Snail
Flail Snail
Flail Snail
Flame Dragon Wyrmling
Flame Eater Swarm
Flame-Scourged Scion
Flameskull
Flamewrath
Flaming Skeleton
Flayed Wraith
Fleecemane Lion
Flesh Colossus
Flesh Golem
Flesh Meld
Flesh Reaver
Fleshdreg
Fleshfiend
Fleshling
Fleshling Bloodletter
Fleshpod Hornet
Fleshspurned
Fleshwurm
Flimp Shagglecran
Flind
Flind
Flithidir
Flitterstep Eidolon
Flowershroud
Flumph
Flutterflesh
Flux Blastseeker
Fluxcharger
Flying Ape
Flying Horror
Flying Monkey
Flying Polyp
Flying Polyp Body
Flying Rocking Horse
Flying Snake
Flying Sword
Fog Giant
Folk of Leng
Fomorian
Fomorian Deep Crawler
Fomorian Noble
Fomorian Warlock of the Dark
Foo Dog
Forest Drake
Forest Emperor
Forest Falcon
Forest Hunter Shadow Fey Elves
Forest Marauder
Forester's Bane
Forge Guardian
Forlarren
Formless Spawn
Four-Armed Gargoyle
Fox
Foxfire Ooze
Foxin
Foxwere
Fractal Golem
Fractal Mascot
Fragment of Krokulmar
Fragrant one
Fragrite
Fraternity of Order Law Bender
Fraughashar
Fraz-Urb'luu
Fraz-Urb'luu
Frilled Deathspitter
Frog
Froghemoth
Froghemoth
Froghemoth
Froghemoth Elder
Froghoul
Frontline Medic
Frost Druid
Frost Giant
Frost Giant Everlasting One
Frost Giant Ice Shaper
Frost Giant Jarl
Frost Giant of Evil Water
Frost Giant Skeleton
Frost Giant Zombie
Frost Mole
Frost Salamander
Frost Worm
Frostmourn
Frostveil
Frulam Mondath
Fulad-Zereh
Fulminar
Fume Drake
Fungal Servant
Fungoid
Fungus Bat
Fungus Gargoyle
Furnace Golem
Fury of Kostchtchie
Fusion Elemental
Future Yithian
Fyr
Gaj
Gaki
Galazeth Prismari
Galeb Duhr
Galidroo
Gallows Speaker
Gallows Tree
Gallows Tree Zombie
Galsariad Ardyth (Tier 1)
Galsariad Ardyth (Tier 2)
Galsariad Ardyth (Tier 3)
Galvan Magen
Galvanic Blastseeker
Galvanice Weird
Gar Shatterkeel
Gar Shatterkeel (with Lair Actions)
Gargantua
Gargoctopus
Gargoyle
Garlicle
Garret Levistusson
Garroter Crab
Gas Spore
Gaunt One
Gauth
Gazellean
Gazer
Gbahali
Gear Mage
Gearforged Templar
Gearkeeper Construct
Geist
Gelatinous Cube
Gelectrode
Gem Greatwyrm
Gem Stalker
Generic Demon
Generic Devil
Generic Dragon
Generic Lycanthrope
Generic Animal
Generic Golem
Generic Monstrosity
Generic Aberration
Geonid
Gerridae
Geryon
Geryon
Ghald
Ghalta, Primal Hunger
Ghast
Ghast of Leng
Ghillie Dubh
Ghost
Ghost Ammonite
Ghost Boar
Ghost Dragon
Ghost Dragon
Ghost Dwarf
Ghost Knight
Ghost of Ib
Ghostblade Eidolon
Ghostwalk Spider
Ghoul
Ghoul Bat
Ghoulsteed
Ghul
Giant Albino Bat
Giant Ant
Giant Ant Exoskeleton
Giant Ant Queen
Giant Ape
Giant Armadillo
Giant Badger
Giant Bat
Giant Beetle Exoskeleton
Giant Boar
Giant Bombardier Beetle
Giant Centipede
Giant Clam
Giant Constrictor Snake
Giant Coral Snake
Giant Crab
Giant Crab Exoskeleton
Giant Crayfish
Giant Crocodile
Giant Dragonfly
Giant Eagle
Giant Eel
Giant Electric Catfish
Giant Elk
Giant Fire Beetle
Giant Four-Armed Gargoyle
Giant Frilled Lizard
Giant Frog
Giant Goat
Giant Goose
Giant Honey Bee
Giant Horsefly
Giant Husk
Giant Hyena
Giant Ice Toad
Giant Leech
Giant Lightning Eel
Giant Lizard
Giant Lynx
Giant Mongoose
Giant Moray Eel
Giant Moth
Giant Octopus
Giant Owl
Giant Ox
Giant Poisonous Snake
Giant Ram
Giant Rat
Giant Rhinoceros Beetle
Giant Rimewing Moth
Giant Scorpion
Giant Sea Eel
Giant Sea Horse
Giant Sea Horse
Giant Shark
Giant Shark Bowl
Giant Shockwing Moth
Giant Skeleton
Giant Slicer Beetle
Giant Sloth
Giant Slug of P'nahk
Giant Snail
Giant Snow Beetle
Giant Sootwing Moth
Giant Space Hamster
Giant Spider
Giant Strider
Giant Strider
Giant Subterranean Lizard
Giant Tick
Giant Toad
Giant Vampire Bat
Giant Vulture
Giant Walrus
Giant Wasp
Giant Water Beetle
Giant Water Scorpion
Giant Weasel
Giant Wolf Spider
Giat Snapping Turtle
Gibbering Mouther
Gibberling
Gibberling
Giff
Giff Shipmate
Giff Shock Trooper
Giff Warlord
Gigant
Gilded Devil
Gill-man
Gillmonkey
Gingwatzim
Ginormous Squirrel
Girallon
Girallon Zombie
Gishath, Sun's Avatar
Githyanki Anarch
Githyanki Buccaneer
Githyanki Enlightened
Githyanki Gish
Githyanki Gish
Githyanki Kith'rak
Githyanki Kith'rak
Githyanki Knight
Githyanki Star Seer
Githyanki Supreme Commander
Githyanki Supreme Commander
Githyanki Warrior
Githyanki Xenomancer
Githzerai Anarch
Githzerai Enlightened
Githzerai Futurist
Githzerai Monk
Githzerai Traveler
Githzerai Uniter
Githzerai Zerth
Glabrezu
Glacial Corruptor
Glacial Ooze
Glacier Behemoth
Gladeborn Hunter
Gladeborn Trapper
Gladiator
Glaive
Glass Gator
Glass Golem
Glasswork Golem
Gloamwing
Gloom Crawler
Gloom Flower
Gloom Weaver
Gloomstalker
Glory
Gnarljak
Gnarlwood
Gnoll
Gnoll Deathknight
Gnoll Deathmage
Gnoll Fang of Yeenoghu
Gnoll Flesh Gnawer
Gnoll Flesh Gnawer
Gnoll Havoc Runner
Gnoll Hunter
Gnoll Hunter
Gnoll Pack Lord
Gnoll Slaver
Gnoll Vampire
Gnoll Witherling
Gnoll Witherling
Gnome Ceremorph
Gnome Squidling
Gnomish Knife Cultist
Gnoph-Keh
Gnorri Hunter
Goat
Goat-Knight Steed
Goat-Man
Goblin
Goblin Alchemist
Goblin Boss
Goblin Psi Brawler
Goblin Psi Commander
Goblin Ritualist
Gohl (Hydra Cloud)
Gold Dragon Wyrmling
Gold-Forged Sentinel
Golden Cat
Golgari Shaman
Goliath Giant-Kin
Goliath Longlegs
Goliath Warrior
Goliath Werebear
Gorao-Ka
Gorbel
Goreling
Gorgimera
Gorgon
Gorilla Bear
Goristro
Graknork
Grandfather Oak
Granite Juggernaut
Grave Behemoth
Grave Sage
Grave Titan
Gravecrawler
Graveslayer
Graveyard Dragon
Gray Nisp
Gray Ooze
Gray Orc
Gray Render
Gray Render
Gray Scavver
Gray Slaad
Gray Thirster
Graz'zt
Graz'zt
Great Gray Owl
Great Grey Wolf Sif
Greater Basilisk
Greater Boneneedle
Greater Death Dragon
Greater Fire Crab
Greater Ghast of Leng
Greater Lunarchidna
Greater Rakshasa
Greater Scrag
Greater Star Spawn Emissary
Greater Zombie
Greed Swarm
Green Abishai
Green Abishai
Green Abyss Orc
Green Brain
Green Dracolisk
Green Dragon Wyrmling
Green Guardian Gargoyle
Green Hag
Green Knight of the Woods
Green Slaad
Grell
Grell Psychic
Gremishka
Gremlin
Grick
Grick Alpha
Griffon
Griffon Cavalry Rider
Grim Jester
Grimlock
Grimm
Grimmlet
Grimmlet Swarm
Grindylow
Grinning Cat
Grippli
Grippli Warrior
Grisha
Groff
Grog Strongjaw
Grove Bear
Grove Guardian
Grue (type 1)
Grue (type 2)
Grung
Grung
Grung Elite Warrior
Grung Elite Warrior
Grung Wildling
Grung Wildling
Gruul Goblin
Guard
Guard Drake
Guard Drake
Guardian Giant
Guardian Naga
Guardian of Gorm
Guardian Portrait
Guardian Shadow Fey Elves
Gug
Gug
Gug
Gugalanna
Guiguai
Gulon
Gulper Behemoth
Gulper Eel
Gumienniki
Gunvald Halraggson
Gynosphinx
Gypsosphinx
Hadozee Explorer
Hadozee Shipmate
Hadozee Warrior
Hadrosaurus
Haeldar Krakensbane
Hag of the Fetid Gaze
Haint
Hair Golem
Halaster Blackcloak
Haleshi
Half-Black Dragon Warlord
Half-ogre
Half-orc Barbarian
Half-Orc Warpriest
Half-Red Dragon Veteran
Hallowed Reed
Hamadryad
Handmaiden of Sorrow
Hands of Havoc Fire Starter
Hanged Man
Hangman Tree
Hantu Penanggal
Hanu-naga
Harbinger of Wrath
Hare
Harefolk
Harengon Brigand
Harengon Sniper
Harmonium Captain
Harmonium Peacekeeper
Harpy
Harpy Matriarch
Hashalaq Quori
Hastur
Haugbui
Haunted Giant
Hawanar Genie
Hawk
Hawkfox
Hawktoad
Hazvongel
Headless Horseman
Heavy Cavalry
Hebi-Doku
Heggarna
Helashruu
Helix Moth Adult
Helix Moth Larva
Hell Hound
Hellenrae
Hellfire Engine
Hellfire Engine
Hellwasp
Helmed Horror
Herald of Blood
Herald of Darkness
Herald of Fire
Herald of Rot
Herald of Slaughter
Herald of the Great Wyrm
Herald of the Void
Herald of Undeath
Heralds of Dust Remnant
Hertilod
Hexaton Modron
Hezrou
Hieroglyphicroc
Hierophant Lich
High Cimota
High Priest of Shub-Niggurath
Hill Giant
Hill Giant Avalancher
Hippocamp
Hippocampus
Hippogriff
Hlam
Hoar Fox
Hoard Drake
Hoard Golem
Hoard Mimic
Hoard Scarab
Hoarfrost Drake
Hobgoblin
Hobgoblin Captain
Hobgoblin Devastator
Hobgoblin Devastator
Hobgoblin Iron Shadow
Hobgoblin Iron Shadow
Hobgoblin Warlord
Hodag
Holler Spider
Hollow Dragon
Hollyphant
Homarid
Homunculus
Hongaek
Hooden Horse
Hook Horror
Hook Horror Spore Servant
Horakh
Horizonback Tortoise
Horncaller
Horned Devil
Horned Serpent
Horrid Plant
Hound Archon
Hound of the Night
Hound of Tindalos
Hound of Tindalos
Howler
Howler
Howler Baboon
Howling Hatred Initiate
Howling Hatred Priest
Hrabbaz
Hraesvelgr the Corpse Swallower
Hrigg Roundrook
Hriggala, Jaws of the Unsated God
Huecambra
Huggermugger
Huli Jing
Hulking Crab
Hulking Whelp
Humanoid Mutate
Hundred-Handed One
Hundun
Hungry Sorrowsworn
Hunter Shark
Hunting Horror
Hunting Horror
Hurricane
Husk
Husk Zombie
Hutijin
Hutijin
Hverhuldra
Hyaenodon
Hybrid Brute
Hybrid Flier
Hybrid Poisoner
Hybrid Shocker
Hybrid Spy
Hydra
Hydralisk
Hydroloth
Hydroloth
Hyena
Hypnos Magen
Hythonia
Ia’Affrat
Iarno "Glasstaff" Albrek
Ice Bogie
Ice Devil
Ice Drake
Ice Elemental
Ice Golem
Ice Maiden
Ice Mephit
Ice Toad
Ice Troll
Ice Troll
Icewind Kobold
Icewind Kobold Zombie
Ichneumon
Ichor Ooze
Idolic Deity
Iggwilv the Witch Queen
Igniguana
Ijiraq
Ikuchi
Illhveli, Kembingur
Illhveli, Nauthveli
Illthid Claw
Illusionist
Illusionist Wizard
Imix
Immature Slime Mold
Immortal Lotus Monk
Imoen
Imp
Imp Dragon
Imperial Dragon Wyrmling
Imperial Ghoul
Imy-Ut Ushabti
Incarnate Gloom
Incinis
Incubus
Indentured Spirit
Indominus Rex
Infantryman
Infected Elder Brain
Infernal Centaur
Infernal Knight
Infernal Swarm
Infestation Swarm
Infestor
Initiate of the Elder Elementals
Ink Devil
Ink Guardian
Inkling
Inkling Mascot
Inquisitor of the Mind Fire
Inquisitor of the Sword
Inquisitor of the Tome
Inspired
Intellect Devourer
Intellect Snare
Invisible Stalker
Iriad
Irid
Iron Cobra
Iron Consul
Iron Defender
Iron Ghoul
Iron Golem
Iron Golem
Iron Sphere
Iron Teeth of Baba Yaga
Ironscale Hydra
Irvan Wastewalker (Tier 1)
Irvan Wastewalker (Tier 2)
Irvan Wastewalker (Tier 3)
Isolde
Isonade
Isperia
Issar Kronenstrom
Istarian Drone
Istrid Horn
Ixitxachitl
Ixitxachitl Cleric
Iymrith The Dragon
Izek Strazni
J’ba Fofi
Jaanavar Jal
Jabberwock
Jack of Strings
Jack-in-Irons Giant
Jackal
Jackal of Darkness
Jackalwere
Jaculi
Jaculi
Jaculus
Jade Tigress
Jaheira
Jalester Silvermane
Jammer Leech
Jamna Gleamsilver
Jarlaxle Baenre
Jarod Vod Savo
Jarund Elkhardt
Jermlaine
Jiangshi
Jiangshi
Jim Darkmagic
Jinmenju
Jon Irenicus
Jotun Giant
Jourrael, the Caedogeist
Juiblex
Juiblex
Junk Shaman
Jupiter Bloodsucker
Juvenile Kraken
K'thriss Drow'b
K'Tulah
Kachlian
Kagain
Kakkuu Spyder-Fiend
Kalag
Kalaman Soldier
Kalaraq Quori
Kalashtar
Kalka-Kylla
Kalke
Kallikantzaros
Kamadan
Kamadan
Kamaitachi
Kampfult
Kansaldi Fire-Eyes
Kaorti
Kapak Draconian
Kapi
Kappa
Kapre
Karakura
Karrnathi Undead Soldier
Kas the Betrayer
Kaveph
Kavu Predator
Kech
Keelbreaker Crab
Keg Golem
Keg Robot
Kelek
Kelp Drake
Kelp Eel
Kelpie
Kelpie
Kelubar Demodand
Kender Skirmisher
Kenku
Kettlesteam the Kenku
Keyhole Dragonite
Keyleth, Voice of the Tempest
Kezai
Khargra
Khargra
Khodumodumo
Ki-Rin
Ki-Rin
Kiddywidget
Kikimora
Killer Whale
Killmoulis
Kindori
King Kobold
King Paúl
Kinnara
Kirikari
Kishi
Kitsune
Kivan
Knight
Knight Ab-errant
Knight of the Road
Knucklehead Trout
Koalinth
Koalinth Sergeant
Kobold
Kobold Alchemist
Kobold Bully
Kobold Bully
Kobold Chieftain
Kobold Dragonshield
Kobold Dragonshield
Kobold Hero
Kobold Inventer
Kobold Inventor
Kobold Scale Sorcerer
Kobold Scale Sorcerer
Kobold Scale Sorcerer
Kobold Shaman
Kobold Soldier
Kobold Spellclerk
Kobold Tinkerer
Kobold Trapsmith
Kobold Vampire Spawn
Kobold War Machine
Kokabel, Angel of the Stars
Kolyarut
Kongamato
Koralk (Harvester Devil)
Korred
Korred
Korred
Korrigan
Koschei
Kot Bayun
Kozilek, the Butcher of Truth
Kraghammer Goat-Knight
Krake Spawn
Kraken
Kraken
Kraken Hatchling
Kraken Priest
Kraken Priest
Krampus
Kraul Death Priest
Kraul Warrior
Kruthik Hive Lord
Kryt
Kulmking
Kuo-toa
Kuo-toa Archpriest
Kuo-toa Dreamseer
Kuo-toa Godshaper
Kuo-toa Whip
Kurok-Spirit
Kuunganisha
Kysh
Labyrinth Keeper
Lady Illmarrow
Lady in White
Laeral Silverhand
Laestrigonian Giant
Lake Troll
Lamassu
Lambent Witchfyre
Lamia
Lampad
Land Lamprey
Langdedrosa Cyanwrath
Lantern Archon
Lantern Beetle
Lantern Dragonette
Larval Starspawn
Latrian Flayer
Lava Child
Lava Child
Lava Keeper
Lava Weird
Lawmage
Lazav
Lazivik
Leech Swarm
Lemure
Lemurfolk
Lemurfolk Greyfur
Leng Folk Thief
Leng Necromancer
Leng Spider
Leng Spider
Leonin
Leonin Iconoclast
Leonino
Leprechaun
Leshen
Leshy
Lesser Air Elemental
Lesser Ash Elemental
Lesser Boneneedle
Lesser Death Dog
Lesser Death Dragon
Lesser Dust Elemental
Lesser Earth Elemental
Lesser Fire Crab
Lesser Fire Elemental
Lesser Ice Elemental
Lesser Lightning Elemental
Lesser Lunarchidna
Lesser Magma Elemental
Lesser Metal Elemental
Lesser Mineral Elemental
Lesser Mud Elemental
Lesser Negativ Energy Elemental
Lesser Positiv Energy Elemental
Lesser Radiance Elemental
Lesser Salt Elemental
Lesser Scrag
Lesser Shadow
Lesser Smoke Elemental
Lesser Star Spawn Emissary
Lesser Steam Elemental
Lesser Void Elemental
Lesser Water Elemental
Lesser Wood Elemental
Leucrotta
Leucrotta
Leucrotta, Adult
Leucrotta, Young
Leviathan
Leviathan
Leviathan, Maw of the Seas
Levna Drakehorn
Liara Portyr
Library Automaton
Lich
Lich (in lair)
Lich Hound
Lichen Lich
Light Cavalry
Light Devourer
Light Dragon Wyrmling
Light Drake
Lightning Golem
Lightning Hulk
Lightning Treant
Likho
Liminal Drake
Lindwurm
Lion
Liondrake
Lionwere
Liosalfar
Lithonnite
Living Bigby's Hand
Living Blade of Disaster
Living Burning Hands
Living Cloudkill
Living Demiplane
Living Doll
Living Inseen Servant
Living Iron Statue
Living Lightning Bolt
Living Shade
Living Spellbook
Living Star
Living Wick
Lizard
Lizard King/Queen
Lizardfolk
Lizardfolk Commoner
Lizardfolk Monk
Lizardfolk Render
Lizardfolk Scaleshield
Lizardfolk Shaman
Lizardfolk Subchief
Locathah
Locathah Hunter
Locksmith
Lohezet
Lonely Sorrowsworn
Lord of Vultures
Lord Soth
Lord Varonaen
Lord Zombie
Lorehold Apprentice
Lorehold Apprentice
Lorehold Pledgemage
Lorehold Pledgemage
Lorehold Professor of Chaos
Lorehold Professor of Chaos
Lorehold Professor of Order
Lorehold Professor of Order
Lorelei
Lorghalan Cannonball
Lost Minotaur
Lost Sorrowsworn
Lost Soul
Lothar
Lotus Golem
Lou Carcolh
Loup Garou
Lowarnizel
Loxoda
Luck Dragon
Luck Leech
Lunar Devil
Lunar Dragon Wyrmling
Lunarian
Lurker
Lymarien
Lymarien Swarm
Lynx Creatlach
Lystrosaurus
Mad Piper
Madam Eva
Maegera The Dawn Titan
Maelephant
Mage
Mage Hunter
Mage Hunter Golem
Mage of Usamigaras
Magewright
Maggie Keeneyes (Tier 1)
Maggie Keeneyes (Tier 2)
Maggie Keeneyes (Tier 3)
Magma Bear
Magma Landshark
Magma Mephit
Magma Octopus
Magma Ooze
Magmin
Magmoid
Magnetic Elemental
Mahoru
Major Malleable
Malakbel
Male Steeder
Malformed Kraken
Mallqui
Malphas
Mammon
Mammoth
Mamura
Manabane Scarab Swarm
Manastorm Golem
Mandragora
Mandrake
Mandrake, Great
Mandriano
Mandrill
Manes
Manggus
Mangrove Treant
Manshoon
Mantari
Manticore
Manticore, Heart-Piercer
Mantik
Mantik's Barbed
Mantrap
Margoyle
Mari Lwyd
Marid
Marilith
Markos Delphi
Marlos Urnrayle
Marlos Urnrayle (with Lair Actions)
Marsh Dire
Martial Arts Adept
Martial Arts Adept
Marut
Marut
Mary Greymalkin
Mashin-i-bozorg
Mask Wight
Masked Killer
Masked Okkator
Massive Malleable
Master Adranach
Master Ferrius Ironback
Master of Cruelties
Master of Demon Mountain
Master of Souls
Master of the Five Spires
Master Sage
Master Thief
Master Thief
Mastiff
Mastodon
Matriarch Serpentine Lamia
Mature Dark Young
Maurezhi
Mavka
Maw Demon
Maw Demon
Maw of Sekolah
Maw of Yeenoghu
Mbielu
Mead Archon
Meazel
Medusa
Meenlock
Megaloceros
Megapede
Megapede
Mei Jiao Shou
Meld
Meletian Hoplite
Meloon Wardragon
Memory Web
Mephistopheles
Mercane
Mercion
Mercykiller Bloodhound
Merfolk
Merfolk Salvager
Merfolk Stormcaller
Merregon
Merrenoloth
Merrenoloth
Merrow
Merrow Shallowpriest
Metallic Greatwyrm
Metallic Peacekeeper
Metallic Warbler
Metee-Kolen-Ol
Mezzoloth
Mi-Go
Mi-Go Dimension Walker
Mi-Go Lord
Mi-Go Scientist
Mi-Go Scout
Mi-Go Soldier
Mi-Go Spawnling
Mi-Go Warrior
Mi-Go Worker
Michael McHowlett
Midnight Peddler
Might Sliver
Miirym
Millitaur
Mimic
Mimic Chair
Mimic, Map
Mind Drinker Vampire
Mind Flayer
Mind Flayer Arcanist
Mind Flayer Clairvoyant
Mind Flayer Lich (Illithilich)
Mind Flayer Prophet
Mind Mage
Mind's Eye Matter Smith
Mindrot Thrall
Mindwitness
Mineral Ooze
Minor Malleable
Minotaur
Minotaur Living Crystal Statue
Minotaur Skeleton
Minsc and Boo!
Mirager
Miraj Vizann
Miremal
Mirror Hag
Mirror Shade
Mirrorman
Mirt
Miska the Wolf-Spider
Mist Hulk
Mister Light
Mister Witch
Mistress of Midnight Teeth
Mite
Mite
Mithril Guard
Mngwa
Moderate Malleable
Moghadam
Mold Zombie
Molliver
Moloch
Moloch
Molydeus
Molydues
Monarch Skeleton
Monastic High Curator
Monastic Infiltrator
Monastic Operative
Mongrelfolk
Monkey King
Monodrone
Monolith Champion
Monolith Footman
Monstrous Crayfish
Monstrous Peryton
Montaron and the Laughing Skull
Moon Drake
Moon Nymph
Moon Priestess
Moon-Beast 
Moon-Priest of Nyarlathotep
Moon-Vassal of Nyarlathotep
Moonchild Naga
Moonkite
Moonlight Guardian
Moonstone Dragon Wyrmling
Moorbounder
Mordain the Fleshweaver
Mordakhesh
Mordant Snare
Môrgæn
Morko
Morkoth
Morkoth
Mormesk The Wraith
Morphlit
Morphoi
Morte
Morvudd
Moss Lurker
Mother Hydra
Mother Hydra
Mountain Dryad
Mountain Giant
Mountain Goat
Mountain Nymph
Mountain Strider
Mouse King
Mouth of Grolantor
Mr. Dory
Mud Golem
Mud Hulk
Mud Mephit
Muiral
Mule
Mummy
Mummy Lord
Mummy Lord (in lair)
Mummy of the Deep
Mummy Warrior
Murder Comet
Murder Crow
Murgrik
Mustard Jelly
Musteval Guardinal
Mutant Troll
Mutant Troll
Mwaxanaré
Myconid Adult
Myconid Sovereign
Myconid Sprout
Mydnari
Myling
Myr
Myr Battlesphere
Mytholabe
Mythos Ghast
Mythos Ghoul
Mythos Satyr
Nabassu
Nabassu
Nachzehrer
Naergoth Bladelord
Naes Inuus
Nafas
Nafik
Nagpa
Nagpa
Naiad
Naina
Naina (in Humanoid form)
Naizu-Ha
Nalfeshnee
Nalusa Falaya
Narrak
Narshark
Narzugon
Narzugon
Nass Lantomir's Ghost
Nauk
Nechrichor
Necromancer
Necromancer
Necromancer Wizard
Necromite of Myrkul
Necrophage Ghast
Necrotic Slime
Necrotic Tick
Needle Blight
Needle Lord
Needle Spawn
Neh-thalggu
Neo-Otyugh
Neogi
Neogi Hatchling
Neogi Hatchling Swarm
Neogi Master
Neogi Master
Neogi Pirate
Neogi Void Hunter
Neophron
Neothelid
Nephirron Devil
Nereid
Nergaliid
Neronvain
Nezahal, Primal Tide
Nezznar The Black Spider
Nezznar the Spider
Ngobou
Nharyth
Nian
Nichny
Night Blade
Night Hag
Night Scavver
Night Scorpion
Night-Gaunt
Nightgarm
Nightgaunt
Nightgaunt
Nightmare
Nightmare Shepherd
Nightmare Troll
Nightveil Specter
Nightwalker
Nightwalker
Nihilethic Zombie
Nilbog
Nilbog
Nimblewright
Ningyo
Nintra Siotta
Niv-Mizzet
Nivix Cyclops
Nix Riversong
Nkosi
Nkosi Pridelord
Noble
Noctiny
Nodosaurus
Nonaton Modron
Norker
Norker War Leader
Nosferatu
Noth-Norren
Nothic
NPC
Nupperibo
Nupperibo
Nycaloth
Nyctli
Nyctli Swarm
Nyogtha Body
Nyx-Fleece Ram
Oak Truestrike
Oaken Bolter
Oasis Keeper
Oathbound Seeker
Oblex Spawn
Obsessed Artist
Obzedat Ghost
Occult Extollant
Occult Initiate
Occult Silvertongue
Oceanus (Sea Elf)
Ochre Jelly
Octon Modron
Octopus
Oculo Swarm
Oculorb
Ogre
Ogre "Big Boss"
Ogre Battering Ram
Ogre Battering Ram
Ogre Bolt Launcher
Ogre Chain Brute
Ogre Howdah
Ogre Howdah
Ogre Skeleton
Ogre Zombie
Ogrémoch
Ogrepede
Ogrillon Sellsword
Ogrillon Warmage
Oinoloth
Oinoloth
Okkator Assassin
Old Leng Spider
Olhydra
Oliphaunt
Olive Slime
Olive Slime Zombie
Omin Dran
One-Eyed Shiver
One-Headed Clockwork Dragon
One-Horned Ogre
Oni
Onyx Magistrate
Oozasis
Ooze Master
Ooze-Folk
Ophanim
Ophidiotaur
Ophinix
Ophio Fungus
Oracle
Oracle of Strixhaven
Orc
Orc Acolyte
Orc Berserker
Orc Berserker
Orc Blackguard
Orc Blade of Ilneval
Orc Brute
Orc Champion
Orc Claw of Luthic
Orc Cutthroat
Orc Demonologist
Orc Eye of Gruumsh
Orc Fire Eater
Orc Hand of Gruumsh
Orc Hand of Yurtrus
Orc Hunter
Orc Marauder
Orc Mystic
Orc Necromancer
Orc Nurtured One of Yurtrus
Orc Occultist
Orc Peon
Orc Raid Chief
Orc Ranger
Orc Red Fang of Shargaas
Orc Scout
Orc Shaman
Orc Thug
Orc War Chief
Orc Warlock
Orc Warrior
Orcus
Orcus
Oread
Oreioth
Origami Warrior
Oriq Blood Mage
Oriq Recruiter
Orniraptor
Orobas Devil
Orog
Orphan of the Black
Orthon
Orthon
Orthrus
Ortifex
Orzhov Giant
Oshundo the Alhoon
Ostinato
Oth
Otterfolk
Otyugh
Otyugh Mutate
Ouroban
Ouroboros
Outer Abomination
Outer Mutant Priest of Yog-Sothoth
Outer Mutant Scout
Outer Spawn
Overshadow
Owl
Owl Harpy
Owlbear
Owlbear Matron
Owlwere
Ox
Pact Devil
Pact Drake
Pact Lich
Paige Truestrike
Pal-Rai-Yuk
Pale Screamer
Panther
Paper Drake
Paper Golem
Paper Golem Swarm
Parasite Infested Behir
Pari
Parzelon, King of Secrets
Parzz'val
Past Yithian
Pattern Dancer
Pazuzu
Peat Mammoth
Pech
Pech
Pech
Pech Lithlord
Pech Stonemaster
Pegasus
Peluda Drake
Pelyious Avhoste
Pendragon Beestinger
Pentadrone
Percival de Rolo
Peryton
Pest Mascot
Pestie Mite
Pestilence Swarm
Phaerimm
Phantom
Phantom Warrior
Pharblex Spattergoo
Phase Giant
Phase Spider
Phelddagrif
Philosopher's Ghost
Phisarazu Spyder-Fiend
Phoenix
Phoenix
Phoenix Anvil
Phycomid
Phylaskia
Piasa
Pidlwick II
Piercer
Pike Trickfoot
Pillar of the Lost Magocracy
Pine Doom
Pirate Axe Thrower
Pirate Bosun
Pirate Captain
Pirate Chain Swinger
Pirate Deck Wizard
Pirate First Mate
Pishacha
Pit Fiend
Pixie
Pixie's Umbrella
Pixiu
Plague Spirit
Plaguebringer
Plainscow
Planar Incarnate
Planar Incarnate
Planetar
Plaresh
Plasmid
Plasmoid Boss
Plasmoid Explorer
Plasmoid Warrior
Platinum Golem
Plesiosaurus
Podling
Poena, Duke of Retribution
Poisonous Fire Snake
Poisonous Snake
Polar Bear
Pollenella the Honeybee
Polukranos
Pombero
Pony
Portentia Dran
Possessed Pillar
Poultice Sliver
Precognitive Mage
Preta
Priest
Priest of Blight
Priest of Osybus
Primal Oozer
Primeval Titan
Prismari Apprentice
Prismari Apprentice
Prismari Pledgemage
Prismari Pledgemage
Prismari Prof. of Expression
Prismari Prof. of Expression
Prismari Prof. of Perfection
Prismari Prof. of Perfection
Prismatic Beetle Swarm
Prisoner 13
Proto-Shoggoth
Pseudodragon
Psionic Ashenwight
Psoglav
Psurlon
Psurlon Leader
Psurlon Ringer
Psychic Vampire
Pterafolk
Pteranodon
Pumpkin King
Pumpkin King
Purple Slime
Purple Worm
Purple Wormling
Pustulent Shambler
Pustuloid
Putrescent Slime
Putrid Haunt
Pyrolisk
Qiqirin
Qithukye
Quadricorn
Quadrone
Quaggoth
Quaggoth Spore Servant
Quaggoth Thonot
Quandrix Apprentice
Quandrix Apprentice
Quandrix Pledgemage
Quandrix Pledgemage
Quandrix Prof. of Substance
Quandrix Prof. of Substance
Quandrix Prof. of Theory
Quandrix Prof. of Theory
Quasit
Quavilithku Spyder-Fiend
Queen Asria
Queen of Birds
Queen of Cats
Queen of Scorpions
Queen of Serpents
Quetzalcoatlus
Quickling
Quickserpent
Quickstep
Quickwood
Quiet Soul
Quipper
Qunbraxel
Quoreq
Qwyllion
Radiant Idol
Radiant Spark Swarm
Rageipede
Rahadin
Raider's Worg
Rak Tulkhesh
Rakdos
Rakdos Lampooner
Rakdos Performer
Raklupis Spyder-Fiend
Rakshasa
Ram Sugar
Ramag
Ramag Portal Master
Rangda, Demon Lord of Witches
Ras Nsi
Rat
Rat Hermit
Rat King
Ratatosk
Ratatosk Warlord
Ratfolk
Ratfolk Mercenary
Ratfolk Rogue
Ratfolk Warlock
Rath Modar
Rathar
Rattok
Ravager Slaughter Lord
Ravager Stabby-Stabber
Raven
Ravenala
Ravenfolk Doom Croaker
Ravenfolk Scout
Ravenfolk Warrior
Ravenous Wendigo
Razerblast
Razorleaf
Razorvine Blight
Re-Animated Guard
Re-Animated Laborer
Re-Animated Soldier
Reaper of Bhaal
Reckoner
Red Abishai
Red Abishai
Red Dracolisk
Red Dragon Wyrmling
Red Hag
Red Jester
Red Ruin
Red Slaad
Red-Banded Line
Redbrand Ruffian
Redbrand Ruffian
Redcap
Redcap
Reef Shark
Refraction of Ilvaash
Regisaur
Reigar
Relentless Impaler
Relentless Juggernaut
Relentless Slasher
Relic Sloth
Remallia Haventree
Remnant Chosen
Remnant Cultist
Remorhaz
Repository
Resinous Frog
Retriever
Returned Drifter
Returned Palamnite
Returned Sentry
Revenant
Reynard
Rezmir
Rhan-Tegoth
Rhinoceros
Rhopalocerex, Demon Lord of Deception
Rictavio
Riding Horse
Rift Swine
Righteous Sentinel
Rime Hulk
Rime Worm Grub
Ring Servant
Ringlerun
Rip Tide Priest
Risen Reaver
Risen Warlock
Riverine
Rivermaw Brawler
Rivermaw Stormborn
Roach
Roachling Lord
Roachling Scout
Roachling Skirmisher
Roc
Rock Roach
Rock Troll
Roggenwolf
Ronus
Rootling
Roper
Rosie Beestinger
Rot Troll
Rot Troll
Rothorror
Rotsam
Rotsam Swarm
Rotter
Rotting Wind
Rubblebelt Stalker
Rubezahl
Ruby Ooze
Rug of Smothering
Ruidium Elephant
Ruin
Ruin Grinder
Rum Gremlin
Rum Lord
Runara (Adult Bronze Dragon)
Runeswarm
Runic Colossus
Rusalka
Rusalka
Russet Mold
Rust Drake
Rust Monster
Rutterkin
Ruxithid the Chosen
Ryven
Saber-Toothed Tiger
Sacred Statue
Sacred Statue
Sacred Stone Monk
Saemon Havarian
Sage
Sahuagin
Sahuagin Baron
Sahuagin Blademaster
Sahuagin Champion
Sahuagin Coral Smasher
Sahuagin Deep Diver
Sahuagin Hatchling Swarm
Sahuagin High Priestess
Sahuagin Priestess
Sahuagin Warlock of Uk'otoa
Sahuagin Wave Shaper
Salamander
Salamander Monarch
Salt Devil
Salt Golem
Sammael
Sanbalet
Sand Hag
Sand Silhouette
Sand Spider
Sanddrift Drake
Sandling
Sandman
Sandwyrm
Sane
Sap Demon
Sapphire Dragon Wyrmling
Sapphire Jelly
Sapphire Sentinel
Sarcophagus Slime
Sarevok
Sarsaok
Sasori Fukurowashi
Sasquatch
Satarre Destroyer
Satarre Mystic
Sathaq Worm
Satyr
Satyr Reveler
Satyr Thornbearer
Savage Orc
Savager
Scaladar
Scanlan Shorthalt
Scarecrow
Scarlet Ibis
Scheznyki
Scholar Brain Cylinder
Scholarly Agent
Scholarly Excavator
Scholarly Mastermind
Scion of Chaugnar Faugn
Scion of Grolantor
Scion of Memnor
Scion of Skoraeus
Scion of Stronmaus
Scion of Surtur
Scion of Thrym
Scitalis
Scopikis
Scorchbringer Guard
Scorpion
Scorpion Assassin
Scorpion Cultist
Scourge
Scout
Screaming Devilkin
Screaming Devilkin
Screecher
Scribe Devil
Scrofin
Scroll Mummy
Scuttling Serpentmaw
Scythe Tree
Sea Dragon Qyrmling
Sea Fury
Sea Hag
Sea Horse
Sea Lion
Sea Spawn
Seafallen Captain
Seafallen Crew
Seafallen Host
Seal
Selachian
Selang
Selenelion Twin
Sema
Sentinel in Darkness
Seodra
Septon Modron
Sepulchral Guardian
Sergeant
Serpentfolk
Serpentfolk Alchemist
Serpentfolk of Yig
Serpentine Lamia
Serpopard
Serpopard
Servant of the Unsated God
Servant of the Vine
Servant of Yig
Servitor of the Outer Gods
Servitor Thrull
Servo
Setessan Hoplite
Severin
Shabti
Shadar-Kai Gloom Weaver
Shadar-Kai Shadow Dancer
Shadar-Kai Soul Monger
Shadhavar
Shadow
Shadow Assassin
Shadow Beast
Shadow Blight
Shadow Boxer
Shadow Demon
Shadow Elemental
Shadow Fey Ambassador
Shadow Fey Elves
Shadow Fey Poisoner
Shadow Giant
Shadow Goblin
Shadow Horror
Shadow Mastiff
Shadow Mastiff
Shadow Mastiff Alpha
Shadow of Death
Shadow Ooze
Shadow Rat
Shadow River Lord
Shadow Skeleton
Shadow Troll
Shadowgast
Shadowtouched Umberhulk
Shadrix Silverquill
Shambling Mound
Shantak
Shantak
Shard Swarm
Sharkjaw Skeleton
Sharwyn Hucrele
Shator Demodand
Shell Shark
Shellycoat
Shemeshka
Shemshime
Shield Guardian
Shifter
Shiftshroom
Shimmer Seal
Shipbreaker Sea Serpent
Shippei-Tao
Shoalar Quaderil
Shoalar Quanderil
Shoggoth
Shoggoth
Shoggoth
Shoosuva
Shoosuva
Shoreline Scrapper
Shriekbat
Shrieker
Shroom
Shroud
Shukankor
Shurale
Sibriex
Sibriex
Sigilian
Sildar Hallwinter
Sildar Hallwinter
Silenal
Silver Dragon Wyrmling
Silver Dragon Wyrmling Skeleton
Silver Knight
Silverpaw Dog
Silverpaw Paladin
Silverquill Apprentice
Silverquill Apprentice
Silverquill Pledgemage
Silverquill Pledgemage
Silverquill Prof. of Radiance
Silverquill Prof. of Radiance
Silverquill Prof. of Shadow
Silverquill Prof. of Shadow
Simhamukha
Simurg
Sinensa
Sion
Sir Breaford
Sir Redar, Knight of the Secret Oath
Sir Ursas
Sire of Insanity
Sire of Stagnation
Siren
Sirene
Sivak Draconian
Skabatha Nightshade
Skeemo Weirdbottle
Skein Witch
Skeletal Alchemist
Skeletal Giant Owl
Skeletal Juggernaut
Skeletal Knight
Skeletal Owlbear
Skeletal Polar Bear
Skeletal Swarm
Skeletal Titan
Skeletal Two-Headed Owlbear
Skeleton
Skeleton Lord
Skeleton Warrior
Skeleton Warrior
Skelzi
Skin Bat
Skitterhaunt
Skittering Horro
Skitterwidget
Skulk
Skulk
Skulk
Skull Drake
Skull Lantern
Skull Lasher of Myrkul
Skull Lord
Skull Lord
Skum
Sky Leviathan
Skyjek Roc
Skylla
Skyswimmer
Skyweaver
Slaad Tadpole
Sleipnir
Slime Mold
Slithering Bloodfin
Slithering Tracker
Slithering Tracker
Slithering Tracker
Sliver
Sliver Queen
Slow Storm
Sluagh Swarm
Smaragdine Golem
Smoke Mephit
Smolder Souleater
Snake with a Hundred Mage Hands
Sniffer Beetle
Snow Cat
Snow Giant
Snow Golem
Snow Hag
Snow Leopard
Snow Spider
Snow Terror
Society of Sensation Muse
Solar
Solar Dragon Wyrmling
Soldier
Somberweave
Son of Fenris
Song Angel
Sooze
Sorcerer Brain Cylinder
Soul Eater
Soul Monger
Soul Reaper
Soul Shaker
Space Clown
Space Eel
Space Guppy
Space Hamster
Space Mollymawk
Space Swine
Spark
Spawn of Akyishigal
Spawn of Alquam
Spawn of Arbeyach
Spawn of Chernobog
Spawn of Hriggala
Spawn of Kyuss
Spawn of Parzelon
Spawn of Rhopalocerex
Speaker to the Darkness
Spectator
Specter
Specter (poltergeist)
Spectral Cloud
Spectral Guardian
Spectral Troll
Spellhound
Spellskite
Sperm Whale
Sperman
Spider
Spider Drake
Spider of Leng
Spider Skull
Spider Thief
Spiderdragon
Spined Devil
Spinosaurus
Spire Walker
Spirit
Spirit Lamp
Spirit Naga
Spirit Statue Mascot
Spirit Troll
Spitting Mimic
Spitting Sea Serpent
Spitting Sliver
Splugoth the Returned
Spore Servant Octopus
Sporous Crab
Spotted Lion
Spree
Spring Eladrin
Spring Eladrin
Sprite
Spurred Water Skate
Spy
Squirt the Oilcan
Ssadar
Ssendam, Lord of Madness
Ssurran Defiler
Ssurran Poisoner
Stahnk (Undead Beast)
Stalker of Baphomet
Star Angler
Star Drake
Star Spawn Grue
Star Spawn Hulk
Star Spawn Larva Mage
Star Spawn Larve Mage
Star Spawn Mangler
Star Spawn Seer
Star Spawn Seer
Star Vampire
Star Vampire
Star-Spawn of Cthulhu
Starlight Apparition
Starspawn
Steam Golem
Steam Mephit
Steel Crane
Steel Leaf Kavu
Steel Predator
Steel Predator
Stegocentipede
Stegosaurus
Stellar Rorqual
Stench Kow
Stirge
Stolos
Stone Creeper
Stone Cursed
Stone Cursed
Stone Defender
Stone Giant
Stone Giant Dreamwalker
Stone Giant of Evil Earth
Stone Giant Rockspeaker
Stone Golem
Stone Guardian Golem
Stone Juggernaut
Stone Strix
Stonemelder
Storm Crab
Storm Giant
Storm Giant Quintessent
Storm Giant Quintessent
Storm Giant Skeleton
Storm Giant Tempest Caller
Storm Herald
Storm Lord
Storm Maiden
Storm Spirit
Stormboar
Strahd Von Zarovich
Strahd Zombie
Strahd, Master of Death House
Strahd's Animated Armor
Strangle Weed
Strigoi
Strixhaven Campus Guide
Strobing Fungus
Strongheart
Stryx
Stuhac
Stygian Fat-Tailed Scorpion
Stygian Skeleton
Su-Monster
Subek
Succubus
Sul Khatesh
Suldil Baldoriel
Sulsha
Summer Eladrin
Summer Eladrin
Sunbird
Sunder Shaman
Sunflies
Sunset Raptor
Suppurating Ooze
Suturefly
Svirfneblin
Swamp Adder
Swamp Lily
Swamp Naga
Swampgas Bubble
Swarm of Animated Books
Swarm of Bats
Swarm of Bees
Swarm of Campestris
Swarm of Centipedes
Swarm of Compsognathus
Swarm of Cranium Rats
Swarm of Cranium Rats
Swarm of Esteron
Swarm of Gibberlings
Swarm of Gremishkas
Swarm of Hoard Scarabs
Swarm of Insects
Swarm of Maggots
Swarm of Poisonous Snakes
Swarm of Quippers
Swarm of Rats
Swarm of Ravens
Swarm of Rot Grubs
Swarm of Rot Grubs
Swarm of Scarabs
Swarm of Sorrowfish
Swarm of Squirrels
Swarm of Sunflies
Swarm of Zombie Limbs
Swashbuckler
Swavain Basilisk
Swolbold
Sword Spider
Sword Wraith Commander
Sword Wraith Commander
Sword Wraith Commander
Sword Wraith Warrior
Sword Wraith Warrior
Sylvan Stalker
Sythian Skalderang
Tabaxi
Tabaxi Hunter
Tabaxi Minstrel
Taer
Tai Feng
Talis The White
Tanarukk
Tanazir Quandrix
Tangtal
Tar Ghoul
Tar Ooze
Tarak
Tarkanan Assassin
Tarkun the Dessicated
Tarnhem
Tarrasque
Tarul Var
Taryon Darrington
Tasha the Witch
Tashlyn Yafeera
Tasloi
Tasloi Sniper
Tazelwurm
Technothug
Tecuziztecatl
Tembril
Temp Temble
Tempest Spirit
Temple Dog
Temporal Crawler
Tendriculos
Tendril Puppet
Tentacled Horror
Tentaghoul
Teratashia
Terror Bird
Tetomatli
Tetzimoc, Primal Death
Thalasskoptis
Thayan Apprentice
Thayan Warrior
The Bloated Woman
The Curator, Hell's Collector
The Dark Demon
The Filth
The Forest Queen
The Forgotten Prince
The Gardener
The Haunter
The Holwer
The Hungry
The King in Yellow
The Lord of Blades
The Lost
The Pudding King
The Shadow Pharaoh
Theran Chimera
Thessalar
Thessalar's Homunculus
Thessalheart Construct
Thessalhydra
Thessalkraken
Theullai
Thief Lord
Thin Giant
Tho-Tcho
Thorn Slinger
Thorned Sulfurlord
Thornheart Guardian
Thorny Vegepygmy
Thought Spy
Thousand Teeth
Thrall of Yog-Sothoth
Thread-Bound Constrictor Snake
Three-Headed Clockwork Dragon
Three-Headed Cobra
Thri-Kreen
Thri-kreen Gladiator
Thri-kreen Hunter
Thri-kreen Mystic
Thrummren
Thug
Thurl Merosska
Thursir Giant
Tiamat
Tiberius Inuus
Tidehunter
Tiefling Muralist
Tiger
Time Dragon Wyrmling
Timeless Chronomancer
Timingila
Titanoboa
Titanothere
Titivilus
Titivilus
Tixie Tockworth
Tlacatecolo
Tlexolotl
Tlincalli
Toad King
Tomb Tapper
Topaz Dragon Wyrmling
Tophet
Topi
Tormented Qiqirin
Tortle
Tortle
Tortle Druid
Tortle Druid
Tosculi Drone
Tosculi Elite Bow Raider
Tosculi Hive Queen
Tosculi Jeweled Drone
Tosculi Warrior
Totivillus, Scribe of Hell
Tower Hand
Tower Sage
Transcendent Lunarchidna
Transcendent Order Conduit
Transcendent Order Instinct
Transmuter
Transmuter Wizard
Trapper
Trapper
Treacle
Treant
Treant Sapling
Tree Blight
Tree Skinner
Tressym
Tri-Flower Frond
Tri-Flower Frond
Tribal Warrior
Tricenatorus
Triceratops
Tridrone
Trinket
Triton Master of Waves
Triton Shorestalker
Troglodyte
Troglodyte Champion of Laogzed
Troll
Troll Amalgam
Troll Boar
Troll Mutate
Troll Runt
Trollkin
Trollkin Grunt
Trollkin Reaver
Trollkin Shaman
Tromokratis
Trostani
Truesong Dancer
Truesong Dirge
Tsucora Quori
Tulpa
Tunnel Prawn
Tunnel Worm
Tusk Giant
Tuskaloth
Tusked Crimson Ogre
Tusked Skyfish
Tveirherjar
Twig Blight
Two-Headed Cerberus
Two-Headed Crocodile
Two-Headed Eagle
Two-Headed Owlbear
Two-headed Troll
Typhon
Typhon, Father of Monsters
Tyrannosaurus Rex
Tyrannosaurus Zombie
Tzepharion
Udaak
Ulamog, the Ceaseless Hunger
Ulitharid
Ulitharid
Ulnorya
Ulthar Champion
Ultralisk
Ultroloth
Umber Hulk
Umbral
Un-Man
Undead Phoenix
Undead Sharkenbear
Undead Warchief
Undercity Medusa
Underworld Cerberus
Undine
Undying Councilor
Undying Soldier
Unhatched
Unicorn
Unspeakable Horror
Uraeus
Urbane Magician
Urdimmu
Urochar (strangling Watcher)
Ursa Polaris
Ushabti
Uthgardt Shaman
Vaettir
Valaara
Valenar Hawk
Valenar Hound
Valenar Steed
Valin Sarnaster
Valkruung
Valkyrie
Vallowex
Valygar
Vampirate
Vampirate Captain
Vampirate Mage
Vampire
Vampire (spellcaster)
Vampire (warrior)
Vampire Neonate
Vampire Patrician
Vampire Priestess
Vampire Rose
Vampire Spawn
Vampire Thrall
Vampire Warlock
Vampiric Ixitxachitl
Vampiric Ixitxachitl Cleric
Vampiric Jade Statue
Vampiric Knight
Vampiric Mind Flayer
Vampiric Mist
Vanara
Vangsluagh
Vanifer
Vanifer (with Lair Actions)
Vapor Lynx
Var-Tolai Priest
Vargouille
Vargouille
Vargouille Reflection
Varjra Safahr
Varnoth
Varnyr
Vecna the Archlich
Vegepygmy
Vegepygmy Chief
Vegepygmy Chief
Vegepygmy Commoner/Worker
Vegepygmy Guard
Vegepygmy Moldmaker
Vegepygmy Scavenger
Vegepygmy Thorny Hunter
Vellin Farstride
Vellso
Vellyne Harpell
Velociraptor
Velomachus Lorehold
Venom Elemental
Venom Maw Hydra
Venom Troll
Venom Troll
Venomous Mummy
Vent Linnorm
Verbeeg Longstrider
Verbeeg Marauder
Verdalin
Verin Thelyss
Vesiculosa
Veteran
Veteran Swordbreaker Skeleton
Vex'ahlia
Vexxeh
Viari
Vicious Blood Hawk
Viconia DeVir
Victoro Cassalanter
Viiret
Viktor
Vila
Vile Barber (Siabhra)
Vine Blight
Vine Drake
Vine Golem
Vine Lord
Vine Terror
Vine Troll Skeleton
Vines of Nemthyr
Violet Fungus
Virtuoso Lich
Virulent Sliver
Vladimir Horngaard
Vlazok
Vodyanoy
Void Cultist
Void Dragon Wyrmling
Void Giant
Void Scavver
Void Speaker
Voidling
Voidpool
Voidwracked Mage
Volothamp "Volo" Geddarm
Volt
Voonith
Vorin
Vos'skyriss Serpentfolk
Vos'skyriss Serpentfolk Ghost
Vrock
Vulchling
Vulture
Walking Statue of Waterdeep
Walled Horror
Walnut Dankgrass
Walrus
Wamp
Wampus Cat
Wanyudo
War
War Chaplain
War Machine Golem
War Mage
War Ostrich
War Pig
War Priest
War Priest
War Priest
War Titan
War Troll
War Wyvern
Warden Archon
Wardu
Warduke
Warforged Colossus
Warforged Soldier
Warforged Titan
Warforged Warrior
Warhorse
Warhorse Skeleton
Warlock of the Archfey
Warlock of the Archfey
Warlock of the Fiend
Warlock of the Fiend
Warlock of the Great Old One
Warlock of the Great Old One
Warlock's Trumpetbloom
Warlord
Warmth Thief
Warrior of Madarua
Wasteland Dragon Wyrmling
Wasteland Dragonnel
Wastrilith
Water Elemental
Water Elemental Myrmidon
Water Elemental Myrmidon
Water Horse
Water Leaper
Water Weird
Weasel
Web Troll
Weeping Treant
Weirding Scroll
Wendigo
Were-Mist
Werebat
Werebat
Werebear
Wereboar
Weredactyl
Werehyena
Wererat
Wereraven
Wereshark
Weretiger
Werewolf
Werewolf (Krallenhorde)
Werewolf Alpha
Werewowl
Wersten Kern
Werynax
Wharfling
Wharfling Swarm
Whirling Chandelier
Whisperer in Darkness
Whistler
White Abishai
White Abishai
White Ape
White Dracolisk
White Dragon Wyrmling
White Maw
White Stag
Whymsee (Kraken Priest Variant)
Wicked Skull
Wickerman
Widow Creeper
Wiggan Nettlebee
Wight
Wight Walker
Will-o-wisp
Willowhaunt
Wind Demon
Wind Dragon Wyrmling
Wind Eater
Wind Weasel
Wind's Harp
Windfall
Windharrow
Windwalker Wendigo
Windy Wailer
Winged Ape
Winged Bull
Winged Kobold
Winged Lion
Winged Sliver
Winged Thrull
Winter Eladrin
Winter Eladrin
Winter Sprite
Winter Wolf
Winterghast
Wintergrim
Wirbeln Fungi
Witch Grass
Witch of the Woods
Witch Queen
Witchlight
Witchlight Hands
Witchlight Hands
Witherbloom Apprentice
Witherbloom Apprentice
Witherbloom Pledgemage
Witherbloom Pledgemage
Witherbloom Prof. of Decay
Witherbloom Prof. of Decay
Witherbloom Prof. of Growth
Witherbloom Prof. of Growth
Witherstench
Wizard Kobold
Woe Siphon
Woe Strider
Wolf
Wolf Reaver Dwarf
Wolf Spirit Swarm
Wolf-in-sheep's-clothing
Wolfwere
Wolfwere
Wolfwere Alpha
Wolpertinger
Wood Elf Wizard
Wood Golem
Wood Ward
Wood Woad
Wood Woad
Wooden Golem
Woodwose
Woolly Rhinoceros
Worg
Worker Robot
Worm of Ghroth
Wormhearted Suffragan
Wraith
Wraith Bear
Wraithroot Tree
Wretched Sorrowsworn
Wurm
Wynling
Wyvern
Wyvern Knight
Wyvern-Rider
Xan Moonblade
Xandala
Xanka
Xardorok Sunblight
Xenabsorber
Xhkarsh
Xill
Xing Tian
Xiphus
Xorn
Xvart
Xvart
Xvart Warlock of Raxivort
Xvart Warlock of Raxivort
Xzar the Chaos Clone
Yaga Goo
Yagnoloth
Yakfolk Priest
Yakfolk Warrior
Yakirian
Yan-C-Bin
Yann-An-Oed
Yaojing
Yarnspinner
Yathon
Yavalnoi
Ychen Bannog
Yeenoghu
Yeenoghu
Yek
Yellow Musk Creeper
Yellow Musk Creeper
Yellow Musk Zombie
Yellow Musk Zombie
Yellow Sign Attendant
Yestabrod
Yeth Hound
Yeti
Yeti Tyke
Ygorl, Lord of Entropy
Yochlol
Yothan Commaner
Yothan Designer
Yothan Warrior
Young Amethyst Dragon
Young Black Dragon
Young Black Zombie Dragon
Young Blue Dragon
Young Blue Dragon Zombie
Young Boreal Dragon
Young Brass Dragon
Young Bronze Dragon
Young Cave Dragon
Young Copper Dragon
Young Crystal Dragon
Young Deep Dragon
Young Dragon Turtle
Young Emerald Dragon
Young Faerie Dragon
Young Flame Dragon
Young Gold Dragon
Young Green Dragon
Young Imperial Dragon
Young Kraken
Young Kruthik
Young Light Dragon
Young Lunar Dragon
Young Magma Landshark
Young Mithral Dragon
Young Moonstone Dragon
Young Phoenix
Young Red Dragon
Young Red Shadow Dragon
Young Remorhaz
Young Sapphire Dragon
Young Sea Dragon
Young Sea Serpent
Young Silver Dragon
Young Solar Dragon
Young Spinosaurus
Young Time Dragon
Young Topaz Dragon
Young Void Dragon
Young Wasteland Dragon
Young White Dragon
Young Wind Dragon
Yowler
Yskarakta
Yuan-Ti
Yuan-Ti Abomination
Yuan-Ti Anathema
Yuan-Ti Anathema
Yuan-Ti Broodguard
Yuan-Ti Broodguard
Yuan-Ti Malison
Yuan-Ti Mind Whisperer
Yuan-Ti Mind Whisperer
Yuan-Ti Nightmare Speaker
Yuan-Ti Nightmare Speaker
Yuan-Ti Pit Master
Yuan-Ti Pit Master
Yuan-Ti Pureblood
Yumerai
Yusdrayl
Zacama, Primal Calamity
Zaiden
Zakya Rakshasa
Zalikum
Zanskaran Viper
Zarak
Zaratan
Zaratan
Zaratan
Zargash
Zargon the Returner
Zariel
Zariel
Zegana
Zeitgeist
Zergling
Zetalpa, Primal Dawn
Zikran
Zikzokrishka
Zimwi
Zindar
Ziphius
Ziraj the Hunter
Zmey
Zodar
Zombie
Zombie Clot
Zombie Plague Spreader
Zombie Raven
Zombie Troll
Zoog
Zoog Grove Keeper
Zoog Trapper
Zorbo
Zoryas
Zouyu
Zuggtmoy
Zuggtmoy
Zyz, Scourge of the Skies
"""
MONSTERS_LIST = [m.strip() for m in MONSTERS_INPUT.split('\n') if m.strip()]

@st.cache_data
def cargar_datos():
    archivo_csv = "catalogo_maestro_stls.csv" 
    try:
        df = pd.read_csv(archivo_csv)
        df = df[df["Imagen_URL"] != "Sin imagen"]
        
        df['Etiquetas'] = df['Etiquetas'].fillna('')
        
        if 'Categorias' not in df.columns:
            df['Categorias'] = ''
        df['Categorias'] = df['Categorias'].fillna('')
        df['Titulo'] = df['Titulo'].fillna('Unnamed Miniature').str.strip(' "\'-')
        df['Fecha_dt'] = pd.to_datetime(df['Fecha'])
        df['Año'] = df['Fecha_dt'].dt.year
        df['Mes'] = df['Fecha_dt'].dt.month
        
        # --- NUEVA LÓGICA INTELIGENTE DE SCI-FI ---
        df['Tematica'] = 'Fantasy'
        palabras_scifi = r'invictus|sci-fi|scifi|space|alien|galactic|star warrior'
        
        # Comprobamos si tiene alguna etiqueta scifi
        es_scifi = (df['Categorias'].str.contains(palabras_scifi, case=False, na=False) |
                    df['Titulo'].str.contains(palabras_scifi, case=False, na=False) | 
                    df['Etiquetas'].str.contains(palabras_scifi, case=False, na=False))

        # 1. Separar a Epic Miniatures
        es_epic = df['Autor'].str.contains('epic', case=False, na=False)
        df.loc[es_epic & es_scifi, 'Autor'] = 'epic miniatures sci-fi'
        df.loc[es_epic & es_scifi, 'Tematica'] = 'Sci-Fi'

        # 2. Separar a Crippled God Foundry
        es_cgf = df['Autor'].str.contains('crippled', case=False, na=False)
        df.loc[es_cgf & es_scifi, 'Autor'] = 'crippled god foundry sci-fi'
        df.loc[es_cgf & es_scifi, 'Tematica'] = 'Sci-Fi'
        # ------------------------------------------

        df['Texto_Busqueda'] = (df['Titulo'] + " " + df['Etiquetas'] + " " + df['Categorias']).str.lower()

        races_list = [
            "Generic / Others",
            "Aarakocra", "Aasimar", "Anadi", "Autognome", "Automaton", "Awakened Animal", 
            "Bugbear", "Catfolk", "Centaur", "Changeling", "Conrasu", "Dhampir", 
            "Dragonborn", "Dragonet", "Duergar", "Dwarf", "Eladrin", "Elf", "Fairy", 
            "Firbolg", "Genasi", "Giff", "Githyanki", "Gnome", "Goblin", "Goliath", 
            "Goloma", "Hadozee", "Half-Elf", "Half-Orc", "Halfling", "Harengon", 
            "Hexblood", "Hobgoblin", "Human", "Kashrishi", "Kenku", "Kholo", "Kitsune", 
            "Kobold", "Leonin", "Leshy", "Lizardfolk", "Loxodon", "Minotaur", "Orc", "Owlin", 
            "Plasmoid", "Poppet", "Ratfolk", "Reborn", "Satyr", "Shadar-Kai", "Shifter", 
            "Shoony", "Skeleton", "Strix", "Surki", "Svirfneblin", "Tabaxi", "Tanuki", 
            "Thri-kreen", "Tiefling", "Tortle", "Tripkee", "Triton", "Warforged", 
            "Wayang", "Yuan-Ti", "Drow"
        ]
        
        classes_list = [
            "Artificer", "Barbarian", "Bard", "Cleric", "Druid", "Fighter", 
            "Monk", "Paladin", "Ranger", "Rogue", "Sorcerer", "Warlock", "Wizard"
        ]

        def clasificar_items(texto, lista_referencia, default_val):
            encontrados = [item for item in lista_referencia if item.lower() in texto]
            if encontrados:
                encontrados.sort(key=len, reverse=True)
                return encontrados[0]
            return default_val

        df['Races'] = 'Generic / Others'
        df['Monsters'] = 'Generic / Others'
        df['Classes'] = 'Generic / Others'
        df['Others_Manual'] = '' 
        
        es_fantasia = df['Tematica'] == 'Fantasy'
        df.loc[es_fantasia, 'Races'] = df.loc[es_fantasia, 'Texto_Busqueda'].apply(lambda x: clasificar_items(x, races_list, 'Generic / Others'))
        df.loc[es_fantasia, 'Classes'] = df.loc[es_fantasia, 'Texto_Busqueda'].apply(lambda x: clasificar_items(x, classes_list, 'Generic / Others'))
        df.loc[es_fantasia, 'Monsters'] = df.loc[es_fantasia, 'Texto_Busqueda'].apply(lambda x: clasificar_items(x, MONSTERS_LIST, 'Generic / Others'))

        # =========================================================
        # CAPA DE SOBRESCRITURA MANUAL
        # =========================================================
        archivo_manual = "clasificacion_manual.csv"
        if os.path.exists(archivo_manual):
            try:
                df_manual = pd.read_csv(archivo_manual)
                
                # Solución a celdas vacías
                df_manual = df_manual.fillna("")
                
                df['ID_MMF'] = df['ID_MMF'].fillna('').astype(str).str.replace(r'\.0$', '', regex=True)
                df_manual['ID_MMF'] = df_manual['ID_MMF'].astype(str).str.replace(r'\.0$', '', regex=True)
                
                dict_razas = dict(zip(df_manual['ID_MMF'], df_manual['Raza_Manual']))
                dict_monstruos = dict(zip(df_manual['ID_MMF'], df_manual['Monstruo_Manual']))
                
                if 'Clase_Manual' in df_manual.columns:
                    dict_clases = dict(zip(df_manual['ID_MMF'], df_manual['Clase_Manual']))
                else:
                    dict_clases = {}
                    
                if 'Others_Manual' in df_manual.columns:
                    dict_others = dict(zip(df_manual['ID_MMF'], df_manual['Others_Manual']))
                else:
                    dict_others = {}
                
                mask = df['ID_MMF'].isin(dict_razas.keys())
                df.loc[mask, 'Races'] = df.loc[mask, 'ID_MMF'].map(dict_razas).fillna(df.loc[mask, 'Races'])
                df.loc[mask, 'Monsters'] = df.loc[mask, 'ID_MMF'].map(dict_monstruos).fillna(df.loc[mask, 'Monsters'])
                
                if dict_clases:
                    df.loc[mask, 'Classes'] = df.loc[mask, 'ID_MMF'].map(dict_clases).fillna(df.loc[mask, 'Classes'])
                if dict_others:
                    df.loc[mask, 'Others_Manual'] = df.loc[mask, 'ID_MMF'].map(dict_others).fillna(df.loc[mask, 'Others_Manual'])
                    
            except Exception as e:
                pass 

        return df
    except Exception as e:
        st.error(f"Error cargando datos: {e}")
        return pd.DataFrame()

df = cargar_datos()

if not df.empty:
    st.sidebar.header("🎛️ Search Filters")
    
    tematicas_sel = st.sidebar.multiselect("🌌 Theme", ['Fantasy', 'Sci-Fi', 'Warhammer 40K', 'Warhammer Fantasy', 'Star Wars', 'Trench Crusade', 'Figures'], default=[])
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("👨‍🎨 Creators by Theme")
    
    autores_sel = []
    tematicas_existentes = sorted(df['Tematica'].unique())
    
    for tematica in tematicas_existentes:
        autores_de_tematica = sorted(df[df['Tematica'] == tematica]['Autor'].unique())
        if autores_de_tematica:
            seleccion = st.sidebar.multiselect(f"🎨 {tematica} Creators", autores_de_tematica, default=[])
            autores_sel.extend(seleccion)

    st.sidebar.markdown("---")
    años_sel = st.sidebar.multiselect("📅 Year", sorted(df['Año'].unique(), reverse=True), default=[])
    meses_sel = st.sidebar.multiselect("📆 Month", sorted(df['Mes'].unique()), default=[])

    st.sidebar.markdown("---")
    st.sidebar.subheader("🐉 RPG Filters")
    
    def obtener_etiquetas_individuales(serie):
        etiquetas = set()
        for celdas in serie.dropna():
            for etiqueta in str(celdas).split(','):
                etiqueta_limpia = etiqueta.strip()
                if etiqueta_limpia and etiqueta_limpia != "Generic / Others":
                    etiquetas.add(etiqueta_limpia)
        return sorted(list(etiquetas))

    opciones_razas = obtener_etiquetas_individuales(df['Races'])
    razas_sel = st.sidebar.multiselect("🧝 Races", opciones_razas)
    
    opciones_clases = obtener_etiquetas_individuales(df['Classes'])
    clases_sel = st.sidebar.multiselect("⚔️ Classes", opciones_clases)
    
    opciones_monstruos = obtener_etiquetas_individuales(df['Monsters'])
    monstruos_sel = st.sidebar.multiselect("👹 Monsters", opciones_monstruos)

    st.sidebar.markdown("---")
    st.sidebar.subheader("📦 Others")
    others_sel = st.sidebar.multiselect("🔍 Special Categories", ["Busts", "Scenery", "Props", "Dioramas", "Bases"])

    st.sidebar.markdown("---")
    orden_sel = st.sidebar.selectbox("↕️ Sort by", ["Relevance", "Newest first", "Oldest first", "Name (A-Z)", "Name (Z-A)"])

    # =========================================================
    # CESTA DE PEDIDO
    # =========================================================
    st.sidebar.markdown("---")
    st.sidebar.header("🛒 Tu Lista de Pedido")
    
    if not st.session_state.carrito:
        st.sidebar.info("Aún no has añadido miniaturas a tu lista.")
    else:
        for item_id, item_data in st.session_state.carrito.items():
            st.sidebar.markdown(f"- {item_data['titulo']}")
        
        if st.sidebar.button("🗑️ Vaciar lista"):
            st.session_state.carrito = {}
            st.rerun()
            
        texto_pedido = "Hola, he estado mirando el catálogo y me gustaría pedir presupuesto para estas miniaturas:\n\n"
        for item_data in st.session_state.carrito.values():
            texto_pedido += f"- {item_data['titulo']}\n  {item_data['url']}\n\n"
            
        texto_url = urllib.parse.quote(texto_pedido)
        enlace_wa = f"https://wa.me/?text={texto_url}"
        
        st.sidebar.markdown(f'''
            <a href="{enlace_wa}" target="_blank" style="
                display: block; 
                text-align: center; 
                padding: 10px; 
                background-color: #25D366; 
                color: white; 
                font-weight: bold; 
                border-radius: 5px; 
                text-decoration: none; 
                margin-top: 10px;">
                📱 Enviar Pedido por WhatsApp
            </a>
        ''', unsafe_allow_html=True)

    # --- APLICAR FILTROS DE INTERFAZ ---
    df_mostrar = df.copy()
    
    if tematicas_sel: df_mostrar = df_mostrar[df_mostrar['Tematica'].isin(tematicas_sel)]
    if autores_sel: df_mostrar = df_mostrar[df_mostrar['Autor'].isin(autores_sel)]
    if años_sel: df_mostrar = df_mostrar[df_mostrar['Año'].isin(años_sel)]
    if meses_sel: df_mostrar = df_mostrar[df_mostrar['Mes'].isin(meses_sel)]
    
    if razas_sel: df_mostrar = df_mostrar[df_mostrar['Races'].str.contains('|'.join(razas_sel), na=False)]
    if clases_sel: df_mostrar = df_mostrar[df_mostrar['Classes'].str.contains('|'.join(clases_sel), na=False)]
    if monstruos_sel: df_mostrar = df_mostrar[df_mostrar['Monsters'].str.contains('|'.join(monstruos_sel), na=False)]
    
    if others_sel:
        regex_list = []
        manual_list = []
        
        if "Busts" in others_sel:
            regex_list.append(r'\b(bust|busts|busto|bustos)\b')
            manual_list.append("Busts")
        if "Scenery" in others_sel:
            regex_list.append(r'\b(escenografia|escenografía|scenery|terrain|ruins|building|base)\b')
            manual_list.append("Scenery")
        if "Dioramas" in others_sel:
            regex_list.append(r'\b(diorama|dioramas)\b')
            manual_list.append("Dioramas")
        if "Props" in others_sel:
            regex_list.append(r'\b(prop|props|life size|lifesize|replica)\b')
            manual_list.append("Props")
            
        combined_regex = '|'.join(regex_list)
        
        mask_regex = df_mostrar['Texto_Busqueda'].str.contains(combined_regex, na=False, regex=True)
        mask_manual = df_mostrar['Others_Manual'].str.contains('|'.join(manual_list), na=False)
        
        df_mostrar = df_mostrar[mask_regex | mask_manual]

    # --- MOTOR DE BÚSQUEDA INTELIGENTE COMBINADO ---
    df_mostrar['Score'] = 0
    terminos_a_puntuar = []

    busqueda = st.text_input("🔍 Search by name...", "")
    
    if busqueda:
        df_mostrar = df_mostrar[df_mostrar["Texto_Busqueda"].str.contains(busqueda.lower(), na=False)]
        terminos_a_puntuar.append(busqueda.lower())
    if razas_sel:
        for r in razas_sel: terminos_a_puntuar.append(r.lower())
    if clases_sel:
        for c in clases_sel: terminos_a_puntuar.append(c.lower())
    if monstruos_sel:
        for m in monstruos_sel: terminos_a_puntuar.append(m.lower())
    if others_sel:
        for o in others_sel: terminos_a_puntuar.append(o.lower())

    for termino in terminos_a_puntuar:
        df_mostrar.loc[df_mostrar['Titulo'].str.lower().str.contains(termino, na=False, regex=False), 'Score'] += 100
        df_mostrar.loc[df_mostrar['Categorias'].str.lower().str.contains(termino, na=False, regex=False), 'Score'] += 10
        df_mostrar.loc[df_mostrar['Etiquetas'].str.lower().str.contains(termino, na=False, regex=False), 'Score'] += 1

    # --- APLICAR ORDENACIÓN ---
    if orden_sel == "Relevance":
        if terminos_a_puntuar:
            df_mostrar = df_mostrar.sort_values(by=["Score", "Fecha_dt"], ascending=[False, False])
        else:
            df_mostrar = df_mostrar.sort_values(by="Fecha_dt", ascending=False)
    elif orden_sel == "Newest first":
        df_mostrar = df_mostrar.sort_values(by="Fecha_dt", ascending=False)
    elif orden_sel == "Oldest first":
        df_mostrar = df_mostrar.sort_values(by="Fecha_dt", ascending=True)
    elif orden_sel == "Name (A-Z)":
        df_mostrar = df_mostrar.sort_values(by="Titulo", ascending=True)
    elif orden_sel == "Name (Z-A)":
        df_mostrar = df_mostrar.sort_values(by="Titulo", ascending=False)

    # --- GALERÍA ---
    st.subheader(f"Mostrando {len(df_mostrar)} modelos")
    cols = st.columns(4)
    for i, fila in enumerate(df_mostrar.head(200).itertuples()):
        with cols[i % 4]:
            st.image(fila.Imagen_URL, use_container_width=True)
            st.markdown(f"**{fila.Titulo}**")
            st.caption(f"🎨 {fila.Autor} | 📅 {fila.Año}-{fila.Mes:02d}")
            if fila.Tematica == 'Fantasy':
                if pd.notna(fila.Races) and fila.Races != "Generic / Others" and fila.Races != "": 
                    st.caption(f"🧝 {fila.Races}")
                if pd.notna(fila.Classes) and fila.Classes != "Generic / Others" and fila.Classes != "": 
                    st.caption(f"⚔️ {fila.Classes}")
                if pd.notna(fila.Monsters) and fila.Monsters != "Generic / Others" and fila.Monsters != "": 
                    st.caption(f"👹 {fila.Monsters}")
            
            if pd.notna(fila.Others_Manual) and fila.Others_Manual != "":
                st.caption(f"📦 {fila.Others_Manual}")
            
            st.markdown(f'[🔗 View on MMF]({fila.URL_Web}) | <a href="{fila.Imagen_URL}" target="_blank" download>🖼️ Descargar</a>', unsafe_allow_html=True)
            
            st.write("")
            
            item_id = str(fila.Index)
            if item_id in st.session_state.carrito:
                if st.button("❌ Quitar de la lista", key=f"del_{item_id}", use_container_width=True):
                    del st.session_state.carrito[item_id]
                    st.rerun()
            else:
                if st.button("🛒 Añadir a mi lista", key=f"add_{item_id}", use_container_width=True):
                    st.session_state.carrito[item_id] = {
                        "titulo": fila.Titulo,
                        "url": fila.URL_Web
                    }
                    st.rerun()
            
            st.divider()

st.markdown(
    """
    <style>
    .scroll-top {
        position: fixed;
        bottom: 30px;
        right: 30px;
        background-color: #FF4B4B;
        color: white;
        border-radius: 50%;
        width: 50px;
        height: 50px;
        text-align: center;
        font-size: 24px;
        line-height: 50px;
        text-decoration: none;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.3);
        z-index: 9999;
        transition: background-color 0.3s;
    }
    .scroll-top:hover {
        background-color: #FF0000;
        color: white;
    }
    </style>
    <a href="#inicio" class="scroll-top" title="Volver arriba">⬆️</a>
    """,
    unsafe_allow_html=True
)