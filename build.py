import json,re,unicodedata,html,collections,pathlib
from urllib.parse import quote
D=json.load(open('data.json'))
names="Ain|Aisne|Allier|Alpes-de-Haute-Provence|Hautes-Alpes|Alpes-Maritimes|Ardèche|Ardennes|Ariège|Aube|Aude|Aveyron|Bouches-du-Rhône|Calvados|Cantal|Charente|Charente-Maritime|Cher|Corrèze|Corse|Côte-d’Or|Côtes-d’Armor|Creuse|Dordogne|Doubs|Drôme|Eure|Eure-et-Loir|Finistère|Gard|Haute-Garonne|Gers|Gironde|Hérault|Ille-et-Vilaine|Indre|Indre-et-Loire|Isère|Jura|Landes|Loir-et-Cher|Loire|Haute-Loire|Loire-Atlantique|Loiret|Lot|Lot-et-Garonne|Lozère|Maine-et-Loire|Manche|Marne|Haute-Marne|Mayenne|Meurthe-et-Moselle|Meuse|Morbihan|Moselle|Nièvre|Nord|Oise|Orne|Pas-de-Calais|Puy-de-Dôme|Pyrénées-Atlantiques|Hautes-Pyrénées|Pyrénées-Orientales|Bas-Rhin|Haut-Rhin|Rhône|Haute-Saône|Saône-et-Loire|Sarthe|Savoie|Haute-Savoie|Paris|Seine-Maritime|Seine-et-Marne|Yvelines|Deux-Sèvres|Somme|Tarn|Tarn-et-Garonne|Var|Vaucluse|Vendée|Vienne|Haute-Vienne|Vosges|Yonne|Territoire de Belfort|Essonne|Hauts-de-Seine|Seine-Saint-Denis|Val-de-Marne|Val-d’Oise".split('|')
dep={f'{i:02}':v for i,v in enumerate(names,1)}
dep.update({'2A':'Corse-du-Sud','2B':'Haute-Corse','971':'Guadeloupe','972':'Martinique','973':'Guyane','974':'La Réunion','976':'Mayotte'})
root=pathlib.Path('public');root.mkdir(exist_ok=True)
base='https://debarraslocal.pages.dev'
urls=[]
esc=html.escape
def page(path,title,body,desc):
 file=root/path/'index.html';file.parent.mkdir(exist_ok=True,parents=True)
 url=base+'/'+(path+'/' if path else '')
 urls.append(url)
 verification = '<meta name="google-site-verification" content="8Eum5sM8CKG_pU2vkQdgZWC1FIMhZrVIEEI3VE8otf8" />' if path == '' else ''
 file.write_text(f'''<!doctype html><html lang="fr"><head><meta charset="utf-8">{verification}<meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} | Débarras Local</title><meta name="description" content="{esc(desc)}"><link rel="stylesheet" href="/style.css"></head><body><header><nav><a class="brand" href="/"><span>◆</span> Débarras <em>Local</em></a><a href="/#zones">Départements</a><a href="/guide/">Conseils</a><a class="outline" href="/contact/">Inscrire mon entreprise ↗</a></nav></header><main>{body}</main><footer><nav><b>Débarras Local</b><a href="/contact/">Contact et corrections</a><a href="/infos/">À propos et mentions légales</a><a href="/infos/#vie">Confidentialité</a></nav></footer></body></html>''')
by=collections.defaultdict(list)
cities=collections.defaultdict(list)
for i,(n,c,z,d,a) in D.items():
 by[d].append(i);cities[d,c].append(i)
def city(d,c):return 'ville/'+d+'-'+re.sub('[^a-z0-9]+','-',unicodedata.normalize('NFD',c.lower()).encode('ascii','ignore').decode())
def card(i):
 n,c,z,d,a=D[i]
 return f'<a class="card" href="/entreprise/{i}/"><small>{z} · {esc(c)}</small><b>{esc(n)}</b><strong>Voir la fiche →</strong></a>'
def grid(ids):return '<div class="grid">'+''.join(map(card,sorted(ids,key=lambda i:D[i][0])))+'</div>'
def link(d):return f'<a href="/departement/{d}/">{dep[d]} ({d})</a>'
for i,(n,c,z,d,a) in D.items():
 n=esc(n)
 page('entreprise/'+i,n+' à '+esc(c),f'''<article>{link(d)} / <a href="/{city(d,c)}/">{esc(c)}</a><h1>{n}</h1><p>Siège social · {z} {esc(c)}</p><section><b>SIREN {i}</b> · Activité principale {a or 'non renseignée'}<p>Société active lors du relevé. La commune du siège ne garantit pas une intervention à votre adresse.</p><a class="btn" href="https://annuaire-entreprises.data.gouv.fr/entreprise/{i}">Fiche officielle ↗</a> <a class="outline" href="https://www.google.com/search?q={quote(html.unescape(n)+' '+c+' '+i+' téléphone')}">Rechercher le téléphone ↗</a></section><h2>Avant de demander un devis</h2><p>Précisez le volume, les étages et les objets à conserver. Confirmez les prestations et la zone desservie avec la société.</p><a href="/guide/">Préparer ma demande →</a> · <a href="/contact/?siren={i}">Corriger cette fiche</a></article>''',f'{html.unescape(n)} à {c} ({z}). Consultez le SIREN, le code activité et la fiche officielle.')
for d,ids in by.items():
 page('departement/'+d,'Débarras · '+dep[d],f'<article><a href="/#zones">← Départements</a><h1>Débarras · {dep[d]} ({d})</h1><p>{len(ids)} siège(s) répertorié(s). Choisissez une commune.</p><div class="towns">'+''.join(f'<a href="/{city(d,c)}/">{esc(c)} ({len(cities[d,c])})</a>' for k,c in sorted(cities) if k==d)+'</div>'+grid(ids)+'</article>','Annuaire des entreprises de débarras par commune · '+dep[d])
for (d,c),ids in cities.items():
 page(city(d,c),'Débarras à '+esc(c)+' ('+d+')',f'<article>{link(d)}<h1>Débarras à {esc(c)}</h1><p>Sièges enregistrés dans la commune. Pour élargir la recherche, consultez le département.</p>'+grid(ids)+'</article>',f'Entreprises de débarras à {c}, {dep[d]}. Fiches et liens officiels.')
import shutil
for name in ['style.css','camion.svg']:shutil.copy(name,root)
zones=''.join(f'<a href="/departement/{d}/"><small>{d}</small> {dep[d]} <span>{len(by[d])} →</span></a>' for d in sorted(by))
rows=[[i,n,c,z,d,dep[d]] for i,(n,c,z,d,a) in D.items()]
payload=json.dumps(rows,ensure_ascii=False).replace('<',r'\u003c')
page('','Annuaire des entreprises de débarras en France',f'''<div class="hero"><div><small>● &nbsp; ANNUAIRE FRANCE</small><h1>Trouvez une entreprise de débarras <em>près de chez vous.</em></h1><p>Recherchez parmi {len(D)} sociétés dans {len(by)} départements.</p></div><img src="/camion.svg" alt=""><form role="search"><input type="search" aria-label="Commune, code postal, département ou entreprise" placeholder="Ville, code postal, département…" id="q"><button>Rechercher →</button></form></div>
<div id="results" hidden><h2 aria-live="polite" id="count"></h2><p>Recherche par siège social · <a href="/">Tout afficher</a></p><div class="grid" id="list"></div></div>
<div id="zones"><small>EXPLORER LA FRANCE</small><h2>Par département</h2><p>Nombre de sociétés recensées par département du siège. La couverture est partielle. <a href="/infos/">Méthode de sélection</a></p><div class="zones">{zones}</div></div>
<script>
const data={payload};
const get=id=>document.getElementById(id),q=get('q'),norm=s=>s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]/g,'');
function search(){{
let key=norm(q.value),matches=data.filter(([i,n,c,z,d,l])=>/^[0-9]+$/.test(key)?z.startsWith(key)||d===key||i===key:[n,c,d,l].some(v=>norm(v).includes(key)));
get('results').hidden=!key;get('zones').hidden=!!key;get('list').replaceChildren();
get('count').textContent=matches.length?matches.length+' résultat'+(matches.length>1?'s':''):'Aucun siège trouvé. Essayez le département.';
if(key)for(let [i,n,c,z] of matches){{
let el=document.createElement('a');el.className='card';el.href='/entreprise/'+i+'/';el.innerHTML='<small></small><b></b><strong>Voir la fiche →</strong>';el.firstChild.textContent=z+' · '+c;el.children[1].textContent=n;get('list').append(el)
}}
}}
q.oninput=search;q.form.onsubmit=e=>{{e.preventDefault();search();get(norm(q.value)?'results':'zones').scrollIntoView()}};window.onpageshow=search
</script>''','Trouvez une société de débarras en France par ville, code postal ou département. Consultez les fiches et les données officielles.')
page('guide','Comment préparer un devis de débarras','''<article><small>GUIDE PRATIQUE</small><h1>Préparer un devis de débarras</h1><h2>1. Faites le tour des pièces</h2><p>Photographiez chaque pièce depuis la porte puis depuis l’angle opposé. Comptez à part les gros meubles, les appareils et les cartons. Pensez à la cave et aux combles. Marquez les objets à garder avant la visite.</p><h2>2. Décrivez le trajet jusqu’au camion</h2><p>Indiquez les marches, la taille de l’ascenseur, la distance de stationnement et les meubles à démonter. Un canapé au quatrième étage sans ascenseur demande plus de manutention que le même canapé dans un garage.</p><h2>3. Comparez les mêmes prestations</h2><p>Demandez deux devis détaillant la main-d’œuvre, le transport, le tri, les frais de dépôt et le nettoyage final. Faites préciser la valeur de reprise des objets. Pour une prestation de 850 € avec 200 € de reprise, le solde attendu est de 650 € si tout est inclus.</p><section><b>Message à adapter</b><p>Bonjour, je souhaite vider un logement de … pièces à … avant le … . Il se situe au … étage avec / sans ascenseur. Voici les photos et la liste des objets à conserver. Pouvez-vous confirmer votre disponibilité et préciser le prix total après reprise, nettoyage compris ?</p></section><a href="/">Rechercher une société →</a></article>''','Estimer le volume à débarrasser, préciser les accès et comparer les offres avec un modèle de demande de devis.')
page('contact','Inscription et correction','''<article><h1>Contacter Débarras Local</h1><p>Pour proposer une entreprise ou corriger une fiche, indiquez sa raison sociale, son SIREN, la commune et les informations à vérifier. Pour demander un retrait, précisez simplement la fiche concernée.</p><a class="btn" href="mailto:conseil.afs@gmail.com?subject=Debarras%20Local">Écrire à conseil.afs@gmail.com ↗</a><p>Votre messagerie s’ouvrira. Chaque demande fait l’objet d’un examen manuel. Pour un devis, contactez directement le professionnel.</p></article>''','Demander une inscription, une mise à jour ou un retrait de fiche.')
page('infos','Méthode et mentions légales','''<article><h1>À propos de l’annuaire</h1><p>Source du relevé du 27 décembre 2026 — <a href="https://recherche-entreprises.api.gouv.fr/search?q=debarras">API Recherche d’entreprises</a>, données Sirene de l’Insee, Licence Ouverte 2.0. Une fiche par SIREN, sociétés actives à diffusion publique dont la dénomination contient « débarras », hors entrepreneurs individuels. Les listes locales suivent l’ordre alphabétique des sociétés.</p><p>La sélection est partielle. Le nom commercialement évocateur ne garantit ni les prestations proposées ni leur qualité. Vérifiez la situation actuelle sur la fiche officielle. Aucun avis ni classement payant.</p><h2>Mentions légales</h2><p>Éditeur et directeur de publication — Philippe Lesieur EI, Conseil.afs, SIREN 105 858 328. 2 résidence Pierre Jacques, rue des Chardonnerets, 62600 Groffliers, France. 07 82 09 02 33 · conseil.afs@gmail.com</p><p>Hébergement prévu — Cloudflare, Inc., 101 Townsend St, San Francisco, CA 94107, États-Unis · <a href="https://www.cloudflare.com/">Cloudflare</a>.</p><h2 id="vie">Confidentialité</h2><p>La recherche se déroule dans votre navigateur. L’annuaire ne place aucun cookie publicitaire. L’hébergeur peut traiter les données techniques de connexion. Les liens externes ouvrent des services soumis à leurs propres politiques. Les courriels sont utilisés par l’éditeur pour le suivi des demandes et conservés le temps de leur traitement.</p><a href="/contact/">Accès, correction, opposition ou retrait</a> · <a href="https://www.cnil.fr/">CNIL</a></article>''','Sources publiques, sélection des sociétés, éditeur et confidentialité.')
(root/'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+u+'</loc></url>' for u in urls)+'</urlset>')
(root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml')
print(len(urls))
