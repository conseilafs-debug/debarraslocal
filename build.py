import json,re,unicodedata,html,collections,pathlib
from urllib.parse import quote
D=json.load(open('data.json'))
D.update(json.load(open('enseignes.json')))
for record in D.values():
 if record[2]=='72150' and record[1].replace(' ','-')=='Saint-Georges-De-La-Couee':record[1]='Saint-Georges-de-la-Couée'
contacts={"100087196":["https://diogene-debarras.fr/mentions-legales","01 58 91 31 66"],"102849395":["https://www.csv-debarras.fr/mentions-legales/","06 20 79 37 91"],"398506378":["https://iroisedebarrasnettoyage.fr/mentions-legales-rgpd-iroise-debarras-nettoyage-brest/","07 50 98 80 22"],"499912137":["https://www.christophe-debarras.fr/mentions-l%C3%A9gales/","06 80 22 92 89"],"503250599":["https://atlantic-debarras.com/mentions-legales/","02 98 53 77 76"],"509046066":["https://www.eco-debarras.fr/mentions-legales","06 12 95 05 98"],"511984015":["https://urgencesdebarras.fr/","06 65 30 14 90"],"533232955":["https://www.debarras-var.com/mentions-legales-debarras-var.html","06 23 85 55 57"],"814361416":["https://ab-debarras.fr/mentions-legales","06 28 06 72 22"],"853118727":["https://francedebarras.pro/mentions-legales/","06 09 20 86 54"],"898905468":["https://www.debarrasrhonealpes.fr/mentions-legales-politique-de-confidentialite","06 25 83 08 28"],"902575349":["https://www.aubert-debarras.fr/mentions-legales","04 89 03 97 38"],"918267618":["https://breizh-clean-debarras.fr/mentions-legales","07 63 70 43 00"],"935140970":["https://www.debarraspaysderance.fr/debarras-maison-succession-dinan-st-malo","06 61 52 93 30"],"942781634":["https://www.debarras-du-golfe.fr/mentions-legales","06 58 68 88 19"],"950870337":["https://www.alsace-debarras-67.fr/mentions-legales","06 47 71 10 77"],"980512065":["https://abnkdebarras.com/mentions-legales","06 32 76 41 05"],"981510548":["https://www.grandouestdebarras.fr/mentions-legales/","07 81 61 56 41"]}
emails={"100087196":"contact@diogene-debarras.fr","102849395":"csvservice69@gmail.com","398506378":"iroisedebarrasnettoyage@iroisedebarrasnettoyage.fr","499912137":"christopheedet@orange.fr","503250599":"atlantic.debarras@gmail.com","509046066":"ecodebarras@hotmail.fr","533232955":"contact@debarras-var.com","791156508":"obondebarras62@gmail.com","814361416":"aude@ab-debarras.fr","853118727":"contact@francedebarras.pro","898905468":"entreprisedebarras01@gmail.com","902575349":"contact@aubert-debarras.fr","935140970":"debarraspaysderance@gmail.com","942781634":"debarrasdugolfe@hotmail.com","950870337":"alsace67debarras@gmail.com","980512065":"contact@abnkdebarras.com","981510548":"contact@grandouestdebarras.fr"}
def badge(i):return 'Téléphone disponible · ' if i in contacts or i=='904671658' else ''
removed={i:v for i,v in D.items() if v[-1] in {'01.47Z','68.20B','93.29Z','47.82Z','82.30Z'}}
D={i:v for i,v in D.items() if i not in removed}
activities=dict(line.split(' ',1) for line in """38.11Z Collecte de déchets non dangereux
81.21Z Nettoyage courant de bâtiments
47.79Z Vente de biens d’occasion en magasin
38.32Z Récupération de déchets triés
94.99Z Organisation associative
81.22Z Nettoyage industriel et de bâtiments
47.89Z Commerce sur éventaires et marchés
70.10Z Activités des sièges sociaux
81.29A Désinfection, désinsectisation, dératisation
49.42Z Déménagement
43.11Z Démolition
49.41B Transport routier de proximité
49.41A Transport routier de fret interurbain
46.77Z Commerce de gros de déchets et débris
47.91A Vente à distance sur catalogue général
38.12Z Collecte de déchets dangereux
43.39Z Autres travaux de finition
96.09Z Autres services personnels
81.29B Autres activités de nettoyage
41.20A Construction de maisons individuelles
77.32Z Location de matériel de construction
43.99D Autres travaux spécialisés de construction
95.24Z Réparation de meubles
43.99C Maçonnerie générale""".splitlines())
def activity(i):return activities.get(D[i][-1],'Activité à confirmer')
names="Ain|Aisne|Allier|Alpes-de-Haute-Provence|Hautes-Alpes|Alpes-Maritimes|Ardèche|Ardennes|Ariège|Aube|Aude|Aveyron|Bouches-du-Rhône|Calvados|Cantal|Charente|Charente-Maritime|Cher|Corrèze|Corse|Côte-d’Or|Côtes-d’Armor|Creuse|Dordogne|Doubs|Drôme|Eure|Eure-et-Loir|Finistère|Gard|Haute-Garonne|Gers|Gironde|Hérault|Ille-et-Vilaine|Indre|Indre-et-Loire|Isère|Jura|Landes|Loir-et-Cher|Loire|Haute-Loire|Loire-Atlantique|Loiret|Lot|Lot-et-Garonne|Lozère|Maine-et-Loire|Manche|Marne|Haute-Marne|Mayenne|Meurthe-et-Moselle|Meuse|Morbihan|Moselle|Nièvre|Nord|Oise|Orne|Pas-de-Calais|Puy-de-Dôme|Pyrénées-Atlantiques|Hautes-Pyrénées|Pyrénées-Orientales|Bas-Rhin|Haut-Rhin|Rhône|Haute-Saône|Saône-et-Loire|Sarthe|Savoie|Haute-Savoie|Paris|Seine-Maritime|Seine-et-Marne|Yvelines|Deux-Sèvres|Somme|Tarn|Tarn-et-Garonne|Var|Vaucluse|Vendée|Vienne|Haute-Vienne|Vosges|Yonne|Territoire de Belfort|Essonne|Hauts-de-Seine|Seine-Saint-Denis|Val-de-Marne|Val-d’Oise".split('|')
dep={f'{i:02}':v for i,v in enumerate(names,1)}
dep.update({'2A':'Corse-du-Sud','2B':'Haute-Corse','971':'Guadeloupe','972':'Martinique','973':'Guyane','974':'La Réunion','976':'Mayotte'})
root=pathlib.Path('public');root.mkdir(exist_ok=True)
base='https://debarraslocal.pages.dev'
urls=[]
esc=html.escape
import os
publisher=os.getenv('ADSENSE_PUBLISHER','pub-5659973855434440').strip()
if publisher and not re.fullmatch(r'pub-[0-9]{16}',publisher):
 raise ValueError('ADSENSE_PUBLISHER doit être au format pub- suivi de 16 chiffres')
ads_file=root/'ads.txt'
if publisher:
 ads_file.write_text(f'google.com, {publisher}, DIRECT, f08c47fec0942fa0\n')
else:
 ads_file.unlink(missing_ok=True)
def editorial_slot(slug):
 # Aucun script tiers. Activer uniquement après validation du site et configuration du consentement.
 return f'<div data-ad-position="fin-guide" data-guide="{slug}" hidden></div>'
def page(path,title,body,desc):
 ads_meta=f'<meta name="google-adsense-account" content="ca-{publisher}">' if publisher and not path else ''
 file=root/path/'index.html';file.parent.mkdir(exist_ok=True,parents=True)
 url=base+'/'+(path+'/' if path else '')
 urls.append(url)
 verification = '<meta name="google-site-verification" content="8Eum5sM8CKG_pU2vkQdgZWC1FIMhZrVIEEI3VE8otf8" />' if path == '' else ''
 file.write_text(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">{verification}{ads_meta}<link rel="canonical" href="{url}"><meta property="og:title" content="{title} | Débarras Local"><meta property="og:url" content="{url}"><meta property="og:description" content="{esc(desc)}"><link rel="icon" href="/camion.svg"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} | Débarras Local</title><meta name="description" content="{esc(desc)}"><link rel="stylesheet" href="/style.css"></head><body><header><nav><a class="brand" href="/"><span>◆</span> Débarras <em>Local</em></a><a href="/#zones">Départements</a><a href="/guide/">Préparer un devis</a><a class="outline" href="/contact/">Inscrire mon entreprise ↗</a></nav></header><main>{body}</main><footer><nav><b>Débarras Local</b><a href="/#conseils">Guides pratiques</a><a href="/contact/">Contact et corrections</a><a href="/infos/">À propos et mentions légales</a><a href="/infos/#vie">Confidentialité</a></nav></footer></body></html>''')
by=collections.defaultdict(list)
cities=collections.defaultdict(list)
for i,(n,c,z,d,a) in D.items():
 by[d].append(i);cities[d,c].append(i)
def city(d,c):return 'ville/'+d+'-'+re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFD',c.lower()).encode('ascii','ignore').decode())
def card(i):
 n,c,z,d,a=D[i]
 return f'<a class="card" href="/entreprise/{i}/"><small>{z} · {esc(c)}</small><b>{esc(n)}</b><span>{badge(i)}{activity(i)}</span><strong>Voir la fiche →</strong></a>'
def grid(ids):return '<div class="grid">'+''.join(map(card,sorted(ids,key=lambda i:D[i][0])))+'</div>'
def link(d):return f'<a href="/departement/{d}/">{dep[d]} ({d})</a>'
redirects=set()
for k,(_,town,_,dept,_) in removed.items():
 target='/departement/'+dept+'/' if dept in by else '/'
 redirects.add('/entreprise/'+k+'/ '+target+' 302')
 if (dept,town) not in cities:redirects.add('/'+city(dept,town)+'/ '+target+' 302')
 if dept not in by:redirects.add('/departement/'+dept+'/ / 302')
(root/'_redirects').write_text('\n'.join(sorted(redirects))+'\n')
def related(ids,skip):
 picks=[j for j in sorted(ids,key=lambda j:D[j][1]) if j not in skip][:3]
 return '<h2>Autres structures du département</h2>'+grid(picks) if picks else ''

for i,(n,c,z,d,a) in D.items():
 n=esc(n)
 direct='<p><a class="btn" href="tel:+33321703318">Appeler le 03 21 70 33 18</a> <a class="outline" href="mailto:contact@mercidebarras.fr">Écrire par e-mail</a> <a href="https://mercidebarras.fr/">Site de Merci Débarras ↗</a></p>' if i=='904671658' else ''
 if i in contacts:
  source,phone=contacts[i]
  site=source.split('/')[2]
  direct=f'<p><a class="btn" href="tel:+33{phone.replace(" ","")[1:]}">Appeler le {phone}</a> <a class="outline" href="https://{site}/">Site professionnel ↗</a></p><p>Numéro publié par le professionnel · <a href="{source}">Source et mentions légales</a></p>'
 if i=='791156508':
  direct='<p><a class="outline" href="https://o-bon-debarras.fr/">Site professionnel ↗</a> <a href="https://o-bon-debarras.fr/mentions-legales">Source des coordonnées</a></p>'
 if i in emails:
  direct+=f'<p><a class="btn" href="mailto:{emails[i]}?subject=Demande%20de%20devis%20de%20debarras">Écrire à {emails[i]}</a></p>'
 page('entreprise/'+i,n+' à '+esc(c),f'''<article>{link(d)} / <a href="/{city(d,c)}/">{esc(c)}</a><h1>{n}</h1><p>Siège social · {z} {esc(c)}</p>{direct}<section><b>SIREN {i}</b> · {activity(i)} · Code APE {a or 'non renseignée'}<p>Structure active lors du relevé. Confirmez que cette structure propose le débarras recherché. La commune du siège ne garantit pas une intervention à votre adresse.</p><a class="btn" href="https://annuaire-entreprises.data.gouv.fr/entreprise/{i}">Fiche officielle ↗</a> <a class="outline" href="https://www.google.com/search?q={quote(html.unescape(n)+' '+c+' '+i+' téléphone')}">Rechercher le téléphone ↗</a></section><h2>Avant de demander un devis</h2><p>Précisez le volume, les étages et les objets à conserver. Confirmez les prestations et la zone desservie avec la société.</p><a class="btn" href="/guide/?siren={i}">Préparer ma demande →</a> · <a href="/contact/?siren={i}">Corriger cette fiche</a><p><a href="/prix-debarras/">Comparer deux devis de débarras →</a></p>{related(by[d],{i})}</article>''',f'{html.unescape(n)} à {c} ({z}). Consultez le SIREN, le code activité et la fiche officielle.')
def local(ids):
 counts=collections.Counter(activity(j) for j in ids)
 labels=''.join(f'<li>{esc(label)} · {total}</li>' for label,total in counts.most_common())
 phones=[j for j in ids if badge(j)]
 links=''.join(f'<li><a href="/entreprise/{j}/">{esc(D[j][0])} · {esc(D[j][1])}</a></li>' for j in phones)
 block='<h2>Fiches avec téléphone</h2><ul>'+links+'</ul>' if links else ''
 return f'<section><b>Activités déclarées au registre</b><ul>{labels}</ul><p>Ces activités ne précisent pas si le professionnel vide un logement entier. Confirmez le tri, le transport et la reprise des meubles avant la visite.</p><a href="/guide/">Préparer une demande de devis →</a>{block}</section>'
for d,ids in by.items():
 page('departement/'+d,'Débarras · '+dep[d],f'<article><a href="/#zones">← Départements</a><h1>Débarras · {dep[d]} ({d})</h1><p>{len(ids)} fiche(s) dans {sum(k==d for k,c in cities)} commune(s). Choisissez une commune pour consulter les activités et préparer votre demande.</p><div class="towns">'+''.join(f'<a href="/{city(d,c)}/">{esc(c)} ({len(cities[d,c])})</a>' for k,c in sorted(cities) if k==d)+'</div>'+local(ids)+'<h2>Toutes les fiches</h2>'+grid(ids)+'</article>','Annuaire des entreprises de débarras par commune · '+dep[d])
for (d,c),ids in cities.items():
 page(city(d,c),'Débarras à '+esc(c)+' ('+d+')',f'<article>{link(d)}<h1>Débarras à {esc(c)}</h1><p>{len(ids)} fiche(s) pour le secteur postal {", ".join(sorted(set(D[j][2] for j in ids)))}. La recherche porte sur le siège. Confirmez le lieu d’intervention avec chaque professionnel.</p>'+grid(ids)+f'<h2>Élargir la recherche</h2><p>Le département compte {len(by[d])} fiche(s) au total. Vérifiez le coût du déplacement jusqu’à {esc(c)} en indiquant le code postal et les possibilités de stationnement.</p><a href="/departement/{d}/">Voir le département · {dep[d]} →</a>'+related(by[d],set(ids))+'</article>',f'Entreprises de débarras à {c}, {dep[d]}. Fiches et liens officiels.')
import shutil
for name in ['style.css','camion.svg']:shutil.copy(name,root)
zones=''.join(f'<a href="/departement/{d}/"><small>{d}</small> {dep[d]} <span>{len(by[d])} →</span></a>' for d in sorted(by))
rows=[[i,n,c,z,d,dep[d],badge(i)+activity(i)] for i,(n,c,z,d,a) in sorted(D.items(),key=lambda x:x[1][0])]
payload=json.dumps(rows,ensure_ascii=False).replace('<',r'\u003c')
comparison='''<section class="builder"><h2>Comparer deux offres</h2>
<p>Entrez les montants TTC en euros. Si le prix est déjà net de reprise, indiquez ce prix et laissez la reprise à zéro. Les données restent sur votre appareil.</p>
<form id="compare">'''+''.join(f"""<div><h3>Devis {letter}</h3>
<label>Prestation TTC (€)<input type="number" step="0.01" min="0" required placeholder="Montant du devis"></label>
<label>Frais à ajouter (€)<input type="number" step="0.01" min="0" value="0"></label>
<label>Reprise à déduire (€)<input type="number" step="0.01" min="0" value="0"></label>
<p><strong id="total{letter}"></strong></p></div>""" for letter in 'AB')+'''
<button>Comparer les montants</button></form><p role="status" id="difference"></p>
<script>
const form=document.querySelector('#compare'),money=n=>(Math.abs(n)/100).toLocaleString('fr-FR',{style:'currency',currency:'EUR'}),diff=document.querySelector('#difference');
form.oninput=()=>{diff.textContent='';form.querySelectorAll('strong').forEach(el=>el.textContent='')};
form.onsubmit=e=>{
 e.preventDefault();
 const totals=[...form.querySelectorAll('div')].map(box=>{
 const [cost,fees,credit]=[...box.querySelectorAll('input')].map(el=>Math.round(Number(el.value)*100));
 const total=cost+fees-credit;
 box.querySelector('strong').textContent=(total<0?'Excédent à confirmer : ':'À payer : ')+money(total);
 return total
 });
 const gap=totals[0]-totals[1];
 diff.textContent=gap===0?'Les deux soldes sont identiques.':'Écart de '+money(gap)+' en faveur du devis '+(gap>0?'B':'A')+', à prestations égales.';
 if(Math.min(...totals)<0)diff.textContent+=' Vérifiez par écrit si la différence vous sera versée.';
};
</script></section>'''
guides=[
('prix-debarras','Combien coûte un débarras de maison ?','Comparez deux devis TTC avec les frais de transport, le nettoyage et la reprise de meubles.',"""
<p>Deux maisons de même surface peuvent demander des interventions très différentes. Pour obtenir un prix comparable, décrivez ce qui doit sortir et le chemin à parcourir jusqu’au camion. Une cave pleine de livres peut demander davantage de manutention qu’un salon presque vide.</p>"""+comparison+"""
<h2>Exemple chiffré pour une maison avec garage</h2>
<p>Une première entreprise propose 850 € TTC, transport compris, et reprend les meubles pour 200 €. Il reste 650 € à payer. Une seconde annonce 600 €, auxquels elle ajoute 90 € pour vider le garage. Sans reprise, son total atteint 690 €. La première offre permet donc d’économiser 40 € si le travail est identique.</p>
<p>Ces chiffres illustrent le calcul. Ils ne constituent pas une moyenne nationale.</p>
<h2>Que comprend le prix au mètre cube ?</h2>
<p>Demandez si le volume est estimé avant ou après démontage, et comment seront traités les cartons oubliés lors de la visite. Faites inscrire le coût des rotations, du démontage et du dépôt des déchets. Pour un étage sans ascenseur, précisez aussi la largeur de l’escalier.</p>
<h2>Comparer la fin de chantier</h2><p>Un garage simplement vidé et un garage balayé avec retrait des étagères fixées au mur représentent deux prestations différentes. Demandez une liste commune des pièces à traiter et des tâches exclues, puis comparez le solde de chaque offre.</p>"""),
('debarras-gratuit','Débarras gratuit, dans quels cas est-ce possible ?','Évaluez une proposition de reprise de meubles et identifiez les frais qui peuvent rester à votre charge.',"""
<p>Un débarras peut revenir à zéro si la reprise des objets couvre tous les coûts annoncés. Une visite gratuite ou un devis gratuit laisse ouverte la question du prix de l’intervention.</p>
<h2>Trois résultats pour une même prestation</h2>
<p>Imaginons un chantier facturé 500 € TTC. Avec une reprise de 300 €, il reste 200 € à régler. Avec 500 € de reprise, le solde est nul. Si la reprise atteint 650 €, demandez comment les 150 € d’écart seront traités avant d’accepter.</p>
<h2>Préparer les objets à faire estimer</h2>
<p>Pour un buffet, photographiez la façade, l’intérieur, les marques éventuelles et les défauts. Mesurez la largeur et la profondeur. Pour une série de chaises, indiquez combien sont en bon état. Ces précisions aident le professionnel à estimer la revente et le transport.</p>
<h2>Que faire si seuls les beaux meubles sont repris ?</h2>
<p>Demandez deux chiffrages, l’un pour le logement entier et l’autre pour le seul enlèvement des objets restants. Une reprise gratuite du salon peut laisser à votre charge le garage, les matelas et les cartons de la cave.</p>
<section><b>Phrase à ajouter au devis</b><p>Merci de détailler les objets repris, la valeur déduite, les pièces à vider et le solde TTC à régler après l’intervention. Que se passe-t-il si un meuble est finalement refusé ?</p></section>"""),
('debarras-succession','Comment organiser un débarras après une succession ?','Préparez le tri familial, la visite du professionnel et la remise des clés en préservant les objets à conserver.',"""
<p>Avant de réserver un camion, demandez au notaire chargé de la succession si un inventaire est nécessaire et qui peut autoriser l’enlèvement. Gardez les objets en place tant que ces points restent à clarifier.</p>
<h2>Faire un premier repérage sans rien jeter</h2>
<p>Attribuez un numéro à chaque pièce et prenez une photo d’ensemble. Dans un tableau partagé avec les personnes concernées, notez l’objet, sa pièce, la décision à prendre et la personne à contacter. Réservez une ligne distincte aux papiers, clés et supports numériques.</p>
<h2>Marquer les objets dont le sort est décidé</h2>
<p>Une fois les décisions validées, utilisez trois étiquettes écrites en toutes lettres, « à garder », « à enlever » et « en attente ». Un secrétaire peut par exemple partir, alors que les photos de famille dans ses tiroirs restent à trier. Vérifiez le contenu avant de coller l’étiquette.</p>
<h2>Organiser la visite et la remise des clés</h2>
<p>Faites préciser les dépendances incluses, la reprise des meubles et la procédure si le prestataire retrouve des documents ou des bijoux. Prévoyez une dernière visite avant la restitution des clés. Contrôlez les placards hauts, le grenier, le garage et la cave avec la même liste.</p>
<p>Pour les questions d’inventaire et d’accord des héritiers, consultez le <a href="https://benedetti.notaires.fr/medias/org-5687/shared/1---guide-succession---etude-benedetti.pdf#page=4">guide de succession de l’étude Benedetti (PDF, page 4)</a>.</p>""")]
guides.extend([
('vider-cave-sans-ascenseur','Comment faire vider une cave sans ascenseur ?','Comptez les marches, décrivez le trajet jusqu’au camion et préparez une demande de prix pour une cave en sous-sol.',"""
<p>Pour vider une cave au deuxième sous-sol, commencez par décrire le trajet d’un objet encombrant jusqu’à la rue. Une armoire qui passe dans la porte de la cave peut rester bloquée au premier virage de l’escalier. C’est souvent le détail qui manque sur les photos du contenu.</p>
<h2>Quatre photos à joindre à la demande</h2>
<ol><li>Depuis le seuil, montrez la hauteur des piles et les espaces libres.</li><li>Photographiez les objets volumineux avec leurs dimensions, notamment les étagères métalliques.</li><li>Montrez le passage le plus étroit et le virage du palier. Mesurez la largeur utile entre les rampes.</li><li>Depuis la sortie, indiquez où le véhicule peut s’arrêter et estimez la distance à parcourir.</li></ol>
<h2>Comment décrire le contenu sans connaître le volume ?</h2>
<p>Regroupez les objets par famille. Distinguez par exemple quinze cartons de livres, huit sacs de linge, deux vélos et une armoire démontable. Un carton de livres et un sac de couettes de taille comparable demandent des efforts différents. Signalez séparément les pots de peinture et les appareils hors service pour que le prestataire précise ce qu’il accepte.</p>
<h2>Exemple de demande pour une cave de 8 m²</h2>
<section>Bonjour, ma cave se trouve au deuxième sous-sol, sans ascenseur. Il y a 32 marches, deux portes à clé et environ 25 mètres entre la sortie et la rue. Les étagères restent en place. Pouvez-vous détailler le portage, l’évacuation et le balayage, puis confirmer le montant TTC après visite ?</section>
<h2>Le jour de la visite</h2><p>Vérifiez que le numéro de cave est lisible et que vous disposez de toutes les clés. Montrez les objets à conserver et convenez de la protection des murs du palier. Demandez enfin si un second trajet en camion modifierait le prix.</p>
<p><a href="/prix-debarras/">Comparer deux offres avec les frais de portage</a></p>"""),
('estimer-volume-debarras-m3','Comment estimer le volume à débarrasser en m³ ?','Calculez le volume de vos cartons et meubles avec un outil gratuit, puis préparez une estimation pièce par pièce.',"""
<p>Mesurez les objets tels qu’ils seront transportés. Pour un meuble qui reste monté, multipliez sa largeur par sa profondeur et sa hauteur. Avec trois dimensions en centimètres, divisez le résultat par un million pour obtenir des mètres cubes.</p>
<section class="builder"><h2>Calculateur de volume</h2>
<p>Ajoutez une ligne par groupe d’objets de mêmes dimensions. Vous pourrez retirer chaque ligne séparément.</p>
<form id="volume"><label>Objet<input required maxlength="45" placeholder="Cartons de livres"></label>
<label>Quantité<input type="number" min="1" max="10000" value="1" required></label>
<label>Largeur en cm<input type="number" min="0.1" max="5000" step="0.1" required></label>
<label>Profondeur en cm<input type="number" min="0.1" max="5000" step="0.1" required></label>
<label>Hauteur en cm<input type="number" min="0.1" max="5000" step="0.1" required></label>
<button>Ajouter au calcul</button></form><ul id="items"></ul><strong id="sum" role="status">Total estimé · 0 m³</strong><p>Le calcul est effacé en quittant la page. Il ne tient pas compte des espaces perdus dans le camion.</p></section>
<script>
const form=document.querySelector('#volume'),items=document.querySelector('#items');
const fmt=x=>x.toLocaleString('fr-FR',{maximumFractionDigits:4})+' m³';
function update(){document.querySelector('#sum').textContent='Total estimé · '+fmt([...items.children].reduce((s,l)=>s+Number(l.dataset.v),0))}
form.onsubmit=e=>{
 e.preventDefault();
 const [name,count,w,d,h]=form.querySelectorAll('input'),v=count.value*w.value*d.value*h.value/1000000;
 const row=document.createElement('li'),remove=document.createElement('button');
 row.dataset.v=v;row.textContent=count.value+' × '+name.value+' · '+fmt(v)+' ';
 remove.textContent='Retirer';remove.onclick=()=>{row.remove();update()};
 row.append(remove);items.append(row);update();form.reset();name.focus()
};
</script>
<h2>Exemple avec vingt cartons et une commode</h2>
<p>Un carton de 60 × 40 × 40 cm occupe 0,096 m³. Vingt cartons représentent donc 1,92 m³. Une commode de 120 × 50 × 80 cm ajoute 0,48 m³. Le total géométrique est de 2,40 m³.</p>
<h2>Éviter de compter deux fois le même espace</h2>
<p>Si vous empilez quatre chaises, mesurez la pile complète et indiquez une quantité de un. Si vous démontez une bibliothèque, mesurez le paquet de panneaux. Pour un canapé d’angle séparable, mesurez chaque module. Notez à part les objets fragiles sur lesquels rien ne pourra être posé.</p>
<p>Transmettez votre total avec les photos et le détail des objets au prestataire. Demandez-lui de confirmer le volume facturé avant de <a href="/guide/">finaliser votre demande de devis</a>.</p>"""),
('vider-maison-avant-vente','Quand faire vider une maison avant la remise des clés ?','Organisez le débarras avant une vente avec un calendrier adaptable, une liste des éléments à conserver et une visite de contrôle.',"""
<p>Réservez d’abord un créneau pour contrôler la maison vide. Remontez ensuite le calendrier jusqu’à la visite du professionnel. Cette méthode laisse une marge si une dépendance a été oubliée ou si un meuble nécessite un démontage supplémentaire.</p>
<h2>Trois semaines avant, préciser ce qui reste</h2>
<p>Voici un exemple de planning à adapter à la disponibilité des intervenants. Partez de la liste des équipements convenus avec l’acquéreur. Photographiez les éléments à conserver, notamment les luminaires, les étagères du garage et les appareils de cuisine. Faites clarifier les points incertains avant tout enlèvement.</p>
<h2>Deux semaines avant, organiser la visite</h2>
<p>Demandez au professionnel de parcourir le trajet complet, des combles au portail. Montrez le cabanon, le dessous de l’escalier et les réserves de matériaux. Faites préciser si la prestation inclut le décrochage des rideaux, le démontage des meubles et le balayage. Notez la personne qui ouvrira la maison.</p>
<h2>Quelques jours avant, vider puis contrôler</h2>
<p>Gardez si possible une journée libre entre le chantier et la dernière visite. Reprenez les pièces dans l’ordre du devis avec une liste courte.</p>
<ul><li>Ouvrir chaque placard et vérifier les tiroirs des meubles laissés sur place.</li><li>Contrôler la cave, le grenier, le jardin et les rangements extérieurs.</li><li>Rassembler les clés, télécommandes, notices et accessoires conservés.</li><li>Comparer les photos des éléments à garder avec ce qui est resté.</li></ul>
<h2>Et si vous habitez loin ?</h2>
<p>Convenez d’un appel vidéo à la fin de l’intervention. Demandez des photos prises depuis les mêmes angles qu’avant le chantier. Désignez une personne à joindre si un objet pose question et prévoyez un endroit où le laisser en attendant sa décision.</p>
<p>Si le logement provient d’une succession, lisez aussi <a href="/debarras-succession/">les précautions avant de commencer le tri</a>.</p>""")])
def reading(exclude=''):
 return '<div id="conseils"><h2>Guides pratiques</h2><div class="grid">'+''.join(f'<a class="card" href="/{slug}/"><b>{title}</b><span>{desc}</span><strong>Lire le guide →</strong></a>' for slug,title,desc,_ in guides if slug!=exclude)+'</div></div>'
for slug,title,desc,body in guides:
 page(slug,title,f'<article><a href="/">← Annuaire</a><h1>{title}</h1>{body}{editorial_slot(slug)}<p><a class="btn" href="/guide/">Préparer ma demande de devis →</a></p>{reading(slug)}</article>',desc)
page('','Annuaire des entreprises de débarras en France',f'''<div class="hero"><div><small>● &nbsp; ANNUAIRE FRANCE</small><h1>Un débarras <em>près de chez vous</em></h1><p>Comparez les activités de {len(D)} structures dans {len(by)} départements et préparez votre demande de devis.</p></div><img src="/camion.svg" alt=""><form role="search"><input type="search" aria-label="Commune, code postal, département ou entreprise" placeholder="Ville, code postal, département…" id="q"><button>Rechercher →</button></form><div class="quick">Accès rapide <a href="/departement/75/">Paris</a><a href="/departement/69/">Rhône</a><a href="/departement/62/">Pas-de-Calais</a></div></div><aside><div><b>Besoin d’un devis ?</b><br>Préparez un message à envoyer aux professionnels de votre choix.</div><a class="btn" href="/guide/">Rédiger ma demande →</a><a href="/prix-debarras/#compare">Comparer deux devis →</a><a href="/estimer-volume-debarras-m3/">Calculer mon volume →</a></aside>
<p><label><input id="phone" type="checkbox" style="width:auto"> Afficher uniquement les fiches avec téléphone</label></p>
<div id="results" hidden><h2 aria-live="polite" id="count"></h2><p>Recherche par siège social · <a href="/">Tout afficher</a></p><p id="wider"></p><div class="grid" id="list"></div></div>
<div id="zones"><small>EXPLORER LA FRANCE</small><h2>Par département</h2><p>Nombre de structures recensées par département du siège. La couverture est partielle. <a href="/infos/">Méthode de sélection</a></p><div class="zones">{zones}</div></div>{reading()}
<script>
const data={payload};
const get=id=>document.getElementById(id),q=get('q'),norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]/g,'');
function search(){{
let only=get('phone').checked,key=norm(q.value),exact=data.some(r=>norm(r[2])===key||norm(r[5])===key);
let matches=data.filter(([i,n,c,z,d,l])=>/^(?:[0-9]+|2[ab])$/.test(key)?z.startsWith(key)||norm(d)===key||i===key:exact?[c,l].some(v=>norm(v)===key):[n,c,l].some(v=>norm(v).includes(key)));
get('wider').replaceChildren();
if(!matches.length&&/^[0-9]{{5}}$/.test(key)){{
let row=data.find(r=>key.startsWith(r[4]));
if(row){{let link=document.createElement('a');link.href='/departement/'+row[4]+'/';link.textContent='Voir les autres communes · '+row[5]+' →';get('wider').append(link)}}
}}
if(only)matches=matches.filter(r=>r[6].startsWith('Téléphone'));
get('results').hidden=!key&&!only;get('zones').hidden=!!key||only;get('list').replaceChildren();
get('count').textContent=matches.length?matches.length+' résultat'+(matches.length>1?'s':''):only?'Aucun téléphone publié ici. Décochez le filtre pour voir toutes les fiches.':'Aucun siège trouvé. Essayez le département.';
if(key||only)for(let [i,n,c,z,d,l,act] of matches){{
let el=document.createElement('a');el.className='card';el.href='/entreprise/'+i+'/';el.innerHTML='<small></small><b></b><span></span><strong>Voir la fiche →</strong>';el.firstChild.textContent=z+' · '+c;el.children[1].textContent=n;el.children[2].textContent=act;get('list').append(el)
}}
}}
get('phone').onchange=search;q.oninput=()=>{{search();history.replaceState(null,'',q.value?'/?q='+encodeURIComponent(q.value):'/')}};q.value=new URLSearchParams(location.search).get('q')||'';q.form.onsubmit=e=>{{e.preventDefault();search();get(norm(q.value)||get('phone').checked?'results':'zones').scrollIntoView()}};window.onpageshow=search
</script>''','Trouvez une société de débarras en France par ville, code postal ou département. Consultez les fiches et les données officielles.')
builder="""<section class="builder"><h2>Votre demande en quelques lignes</h2><p id="pro"></p><form id="draft">
<label>Commune et code postal<input required maxlength="90" placeholder="Ex. Berck, 62600"></label>
<label>Lieu à vider<select><option>Maison</option><option>Appartement</option><option>Cave</option><option>Grenier</option><option>Garage</option><option>Local professionnel</option></select></label>
<label>Volume ou objets à retirer<input required maxlength="350" placeholder="Ex. canapé, lit et 12 cartons"></label>
<label>Accès et stationnement<input maxlength="200" placeholder="Ex. 2e étage sans ascenseur"></label>
<label>Date souhaitée<input maxlength="80" placeholder="Ex. avant la fin du mois"></label>
<label><input type="checkbox"> Inclure le nettoyage final</label><button>Générer le message</button></form>
<p>Rédaction locale, sans envoi automatique. Copiez le texte dans votre messagerie.</p>
<div id="out" hidden><textarea rows="9" aria-label="Message à personnaliser"></textarea><button id="copy">Copier le message</button> <span role="status"></span></div></section>
<script>
const form=document.querySelector('#draft'),out=document.querySelector('#out'),msg=out.querySelector('textarea'),statusText=out.querySelector('span');
const id=new URLSearchParams(location.search).get('siren'),company=COMPANIES[id];
if(typeof company==='string'){let link=document.createElement('a');link.textContent='Retour à la fiche de '+company;link.href='/entreprise/'+id+'/';document.querySelector('#pro').append(link)}
form.oninput=()=>out.hidden=true;
form.onsubmit=e=>{
 e.preventDefault();let [place,type,items,access,date,clean]=form.elements;
 msg.value=['Bonjour'+(typeof company==='string'?' '+company:'' )+',','Je souhaite faire réaliser un débarras à '+place.value+' ('+type.value+').','À retirer : '+items.value,access.value?'Accès : '+access.value:'',date.value?'Date souhaitée : '+date.value:'','Intervenez-vous à cette adresse ? Pouvez-vous détailler le tarif TTC incluant manutention, transport, tri et frais de dépôt'+(clean.checked?', ainsi que le nettoyage final':'')+' ? Merci de préciser la valeur de reprise éventuelle et vos disponibilités.','Cordialement'].filter(Boolean).join('\\n');
 out.hidden=false;statusText.textContent='';msg.focus()
};
document.querySelector('#copy').onclick=async()=>{try{await navigator.clipboard.writeText(msg.value);statusText.textContent='Message copié.'}catch{msg.select();statusText.textContent='Texte sélectionné, utilisez la commande Copier.'}};
</script>""".replace('COMPANIES',json.dumps({k:v[0] for k,v in D.items()}).replace('<',r'\u003c'))
page('guide','Comment préparer un devis de débarras','''<article><small>GUIDE PRATIQUE</small><h1>Préparer un devis de débarras</h1>'''+builder+'''<h2>1. Faites le tour des pièces</h2><p>Photographiez chaque pièce depuis la porte puis depuis l’angle opposé. Comptez à part les gros meubles, les appareils et les cartons. Pensez à la cave et aux combles. Marquez les objets à garder avant la visite.</p><h2>2. Décrivez le trajet jusqu’au camion</h2><p>Indiquez les marches, la taille de l’ascenseur, la distance de stationnement et les meubles à démonter. Un canapé au quatrième étage sans ascenseur demande plus de manutention que le même canapé dans un garage.</p><h2>3. Comparez les mêmes prestations</h2><p>Demandez deux devis détaillant la main-d’œuvre, le transport, le tri, les frais de dépôt et le nettoyage final. Faites préciser la valeur de reprise des objets. Pour une prestation de 850 € avec 200 € de reprise, le solde attendu est de 650 € si tout est inclus.</p><section><b>Message à adapter</b><p>Bonjour, je souhaite vider un logement de … pièces à … avant le … . Il se situe au … étage avec / sans ascenseur. Voici les photos et la liste des objets à conserver. Pouvez-vous confirmer votre disponibilité et préciser le prix total après reprise, nettoyage compris ?</p></section><a href="/">Rechercher une société →</a>'''+reading()+'''</article>''','Estimer le volume à débarrasser, préciser les accès et comparer les offres avec un modèle de demande de devis.')
page('contact','Inscription et correction','''<article><h1>Contacter Débarras Local</h1><p>Pour proposer une entreprise ou corriger une fiche, indiquez sa raison sociale, son SIREN, la commune et les informations à vérifier. Pour demander un retrait, précisez simplement la fiche concernée.</p><a class="btn" href="mailto:conseil.afs@gmail.com?subject=Debarras%20Local">Écrire à conseil.afs@gmail.com ↗</a><p>Votre messagerie s’ouvrira. Chaque demande fait l’objet d’un examen manuel. Pour un devis, contactez directement le professionnel.</p><script>const s=new URLSearchParams(location.search).get('siren');if(/^[0-9]{9}$/.test(s))document.querySelector('article .btn').href+='%20-%20Fiche%20'+s</script></article>''','Demander une inscription, une mise à jour ou un retrait de fiche.')
page('infos','Méthode et mentions légales','''<article><h1>À propos de l’annuaire</h1><p>Source du relevé du 27 décembre 2026 — <a href="https://recherche-entreprises.api.gouv.fr/search?q=debarras">API Recherche d’entreprises</a>, données Sirene de l’Insee, Licence Ouverte 2.0. Une fiche par SIREN, structures actives à diffusion publique dont la dénomination, l’enseigne ou le nom commercial contient « débarras ». Certains entrepreneurs individuels sont inclus sous leur enseigne publique. Les coordonnées de contact proviennent des sites des professionnels après rapprochement du SIREN. Sont exclues certaines activités éloignées du débarras (élevage, immobilier, textile sur marché, loisirs et événementiel). Les listes locales suivent l’ordre alphabétique des sociétés.</p><p>La sélection est partielle. Le nom commercialement évocateur ne garantit ni les prestations proposées ni leur qualité. Vérifiez la situation actuelle sur la fiche officielle. Aucun avis ni classement payant.</p><h2>Mentions légales</h2><p>Éditeur et directeur de publication — Philippe Lesieur EI, Conseil.afs, SIREN 105 858 328. 2 résidence Pierre Jacques, rue des Chardonnerets, 62600 Groffliers, France. 07 82 09 02 33 · conseil.afs@gmail.com</p><p>Hébergement — Cloudflare, Inc., 101 Townsend St, San Francisco, CA 94107, États-Unis · <a href="https://www.cloudflare.com/">Cloudflare</a>.</p><h2 id="vie">Confidentialité</h2><p>La recherche se déroule dans votre navigateur. L’annuaire ne place aucun cookie publicitaire. L’hébergeur peut traiter les données techniques de connexion. Les liens externes ouvrent des services soumis à leurs propres politiques. Les courriels sont utilisés par l’éditeur pour le suivi des demandes et conservés le temps de leur traitement.</p><a href="/contact/">Accès, correction, opposition ou retrait</a> · <a href="https://www.cnil.fr/">CNIL</a></article>''','Sources publiques, sélection des sociétés, éditeur et confidentialité.')
(root/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml')
assert len(urls)==len(set(urls)), 'Doublon dans le sitemap'
print(len(urls))
