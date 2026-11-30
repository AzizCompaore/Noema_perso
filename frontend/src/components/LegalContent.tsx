import React from 'react';

const companyAddress = '8 Rue de Paris, 93130 Noisy-le-Sec, France';
const contact = <a className="underline" href="mailto:contact@urielgroup.fr">contact@urielgroup.fr</a>;
const Section: React.FC<{ title: string; children: React.ReactNode }> = ({ title, children }) => <section className="mb-10"><h2 className="mb-3 font-serif text-2xl font-bold text-[#5b3a2e]">{title}</h2><div className="space-y-3 text-sm leading-7 text-neutral-700">{children}</div></section>;

export const PrivacyContent = () => <>
  <Section title="Responsable du traitement">
    <p>Le site de la Résidence NÉOMA est édité par URIEL GROUP, société par actions simplifiée (SAS) de droit français, au capital social de 51 000 €.</p>
    <p>Siège social : {companyAddress}.</p>
    <p>RCS : Bobigny — 850 018 037.</p>
    <p>URIEL GROUP est responsable des traitements de données personnelles qu’elle détermine dans le cadre des formulaires de contact et de demande d’informations du site.</p>
    <p>Contact : {contact}.</p>
  </Section>
  <Section title="Données personnelles collectées">
    <p>Dans le cadre des demandes concernant la Résidence NÉOMA, les informations suivantes peuvent être collectées :</p>
    <ul className="list-disc space-y-2 pl-5">
      <li>Nom et prénom ;</li>
      <li>Adresse email ;</li>
      <li>Numéro de téléphone ou WhatsApp ;</li>
      <li>Pays de résidence ;</li>
      <li>Situation professionnelle ;</li>
      <li>Budget ou capacité financière ;</li>
      <li>Type de projet immobilier ;</li>
      <li>Contenu du message ou de la demande.</li>
    </ul>
    <p>Les données collectées sont limitées aux informations nécessaires à la prise en charge de la demande.</p>
  </Section>
  <Section title="Finalités et bases légales">
    <p>Les données personnelles sont utilisées pour :</p>
    <ul className="list-disc space-y-2 pl-5">
      <li>Répondre aux demandes concernant la Résidence NÉOMA ;</li>
      <li>Fournir des informations sur les appartements et leurs modalités d’acquisition ;</li>
      <li>Comprendre les besoins et les capacités financières déclarées par les acquéreurs potentiels ;</li>
      <li>Organiser les échanges et rendez-vous de suivi ;</li>
      <li>Faciliter, lorsque l’utilisateur le souhaite, une mise en relation avec les partenaires concernés.</li>
    </ul>
    <p>Ces traitements reposent, selon la nature de la demande, sur l’intérêt légitime à répondre aux sollicitations reçues ou sur les démarches précontractuelles demandées par l’utilisateur.</p>
  </Section>
  <Section title="Destinataires des données">
    <p>Les données sont initialement traitées par les personnes habilitées d’URIEL GROUP et ses prestataires techniques. Lorsque l’utilisateur en fait la demande et donne son accord spécifique, certaines informations peuvent être transmises à MBCI – MENIGER-BAMBA Construction &amp; Immobilier, société promotrice de la Résidence NÉOMA, ou aux partenaires financiers concernés par sa demande. Ces transmissions sont limitées aux informations nécessaires à la prise en charge du dossier.</p>
    <p>Aucune transmission à des partenaires situés en Côte d’Ivoire n’est actuellement prévue. Lorsqu’un partenaire reçoit les données pour ses propres finalités, il peut agir en qualité de responsable distinct du traitement, conformément à ses obligations légales.</p>
  </Section>
  <Section title="Conservation des données">
    <p>Les données relatives aux demandes d’informations ne donnant pas lieu à une relation contractuelle sont conservées pendant 12 mois après le dernier échange utile. À l’expiration de cette période, elles sont supprimées ou anonymisées, sauf obligation légale ou nécessité justifiée de conservation.</p>
    <p>Les données liées à une éventuelle relation contractuelle sont conservées conformément aux obligations applicables.</p>
  </Section>
  <Section title="Stockage et sécurité">
    <p>Les données sont enregistrées dans un CRM ou une base de données externe. Elles peuvent être traitées au moyen d’outils de messagerie électronique, de WhatsApp, de gestion de contacts, de suivi de dossiers et de réservation de rendez-vous.</p>
    <p>URIEL GROUP met en œuvre des mesures techniques et organisationnelles appropriées pour protéger les données contre les accès non autorisés, la perte ou la divulgation.</p>
  </Section>
  <Section title="Transferts internationaux">
    <p>L’utilisation de certains prestataires techniques peut entraîner des traitements de données en dehors de l’Espace économique européen. Dans ce cas, les transferts sont encadrés par les mécanismes et garanties prévus par le RGPD.</p>
  </Section>
  <Section title="Droits des utilisateurs">
    <p>Les utilisateurs disposent, dans les conditions prévues par la réglementation, des droits d’accès, de rectification, d’effacement, de limitation, d’opposition et de portabilité.</p>
    <p>Toute demande relative aux données personnelles peut être adressée à {contact}. Les utilisateurs peuvent également saisir la CNIL sur <a className="underline" href="https://www.cnil.fr" target="_blank" rel="noreferrer">www.cnil.fr</a>.</p>
  </Section>
  <Section title="Cookies et traceurs">
    <p>Le site peut utiliser des outils de mesure d’audience et de suivi publicitaire, notamment Google Analytics, Meta Pixel ou des solutions équivalentes. Les traceurs non essentiels soumis à consentement ne sont activés qu’après accord de l’utilisateur.</p>
    <p>Les modalités d’utilisation et de gestion des cookies sont détaillées dans la <a className="underline" href="/politique-des-cookies/">Politique de cookies</a>.</p>
  </Section>
  <Section title="Mise à jour">
    <p>La présente politique peut être actualisée pour tenir compte des évolutions du site, des services proposés ou des obligations légales applicables. La date de dernière mise à jour figure en tête du document.</p>
  </Section>
</>;

export const LegalContent = () => <>
  <Section title="Éditeur du site">
    <p>Le site est édité par URIEL GROUP, société par actions simplifiée (SAS) de droit français, au capital social de 51 000 €.</p>
    <p>Siège social : {companyAddress}.</p>
    <p>Immatriculation : RCS Bobigny — 850 018 037.</p>
    <p>Directeur de la publication : Bop Sandrino.</p>
    <p>Email : {contact}.</p>
  </Section>
  <Section title="Hébergement">
    <p>Le site est hébergé par Hostinger International Ltd., 61 Lordou Vironos Street, 6023 Larnaca, Chypre.</p>
    <p>Site internet : <a className="underline" href="https://www.hostinger.com" target="_blank" rel="noreferrer">www.hostinger.com</a>.</p>
  </Section>
  <Section title="Présentation du programme immobilier">
    <p>Le site est consacré à la présentation de la Résidence NÉOMA, un programme immobilier résidentiel situé à Cocody Angré, Abidjan, en Côte d’Ivoire. La Résidence NÉOMA s’inscrit dans le cadre du programme ÉMERGENCE 180, déployé par URIEL GROUP.</p>
    <p>La promotion immobilière est assurée par MBCI – MENIGER-BAMBA Construction &amp; Immobilier, société promotrice du projet. URIEL GROUP assure l’édition du site, la présentation du programme ainsi que l’information, l’accompagnement et la mise en relation des acquéreurs potentiels avec les partenaires concernés.</p>
  </Section>
  <Section title="Commercialisation et financement">
    <p>Les informations relatives aux appartements, aux prix, aux disponibilités, aux caractéristiques techniques et aux délais de livraison sont communiquées à titre indicatif et peuvent évoluer. Les conditions définitives d’acquisition sont précisées dans les documents contractuels établis avec la société promotrice.</p>
    <p>Les possibilités de financement présentées sur le site sont proposées par la société promotrice et ses partenaires bancaires, sous réserve des conditions d’éligibilité et d’acceptation propres à chaque établissement. URIEL GROUP n’agit pas en qualité d’établissement bancaire et ne garantit pas l’obtention d’un financement.</p>
    <p>Les informations publiées sur le site ne constituent pas, à elles seules, une offre contractuelle de vente immobilière ou de financement.</p>
  </Section>
  <Section title="Propriété intellectuelle">
    <p>Les textes, photographies, plans, illustrations, vidéos, logos et autres contenus du site sont protégés par les dispositions applicables à la propriété intellectuelle. Toute reproduction, représentation, modification ou exploitation non autorisée est interdite, sauf autorisation préalable des titulaires des droits concernés ou exception prévue par la loi.</p>
  </Section>
  <Section title="Responsabilité">
    <p>URIEL GROUP veille à fournir des informations aussi exactes et actualisées que possible. Toutefois, les caractéristiques, prix, disponibilités et calendriers du programme peuvent évoluer. Les illustrations et représentations architecturales sont présentées à titre indicatif, sauf disposition contractuelle contraire.</p>
    <p>Les documents contractuels établis par la société promotrice et les partenaires concernés précisent les engagements applicables à chaque opération. La responsabilité d’URIEL GROUP demeure régie par les dispositions légales applicables.</p>
  </Section>
  <Section title="Données personnelles et cookies">
    <p>Les données personnelles collectées sur le site sont traitées conformément à la réglementation applicable. Les modalités de collecte, d’utilisation et de protection des données sont détaillées dans notre <a className="underline" href="/politique-de-confidentialite/">Politique de confidentialité</a>. Les informations relatives à l’utilisation des cookies et autres traceurs sont disponibles dans notre <a className="underline" href="/politique-des-cookies/">Politique de cookies</a>. Ces documents sont accessibles depuis le pied de page du site.</p>
  </Section>
  <Section title="Contact">
    <p>Pour toute question relative au site internet :</p>
    <p>URIEL GROUP, {companyAddress}.</p>
    <p>Email : {contact}.</p>
  </Section>
</>;

export const CookieContent = () => <>
  <Section title="Objet">
    <p>Le site de la Résidence NÉOMA, édité par URIEL GROUP SAS, peut utiliser des cookies et autres traceurs afin d’assurer son fonctionnement, de mesurer son audience et d’évaluer les performances de ses campagnes de communication relatives à la Résidence NÉOMA.</p>
  </Section>
  <Section title="Catégories de cookies">
    <h3 className="font-bold text-neutral-900">Cookies strictement nécessaires</h3>
    <p>Ces cookies contribuent au fonctionnement, à la sécurité et à la gestion des préférences de confidentialité du site. Ils ne nécessitent pas de consentement lorsqu’ils répondent aux conditions légales d’exemption.</p>
    <h3 className="font-bold text-neutral-900">Cookies de mesure d’audience</h3>
    <p>Des outils tels que Google Analytics peuvent être utilisés pour analyser la fréquentation du site, comprendre l’utilisation de ses pages et améliorer la présentation du programme immobilier. Ces traceurs sont soumis au consentement préalable lorsqu’ils ne bénéficient pas d’une exemption applicable.</p>
    <h3 className="font-bold text-neutral-900">Cookies publicitaires</h3>
    <p>Des outils tels que Meta Pixel ou Google Ads peuvent être utilisés pour mesurer les résultats des campagnes publicitaires consacrées à la Résidence NÉOMA et aux possibilités d’acquisition immobilière. Ces traceurs nécessitent le consentement préalable de l’utilisateur.</p>
  </Section>
  <Section title="Gestion du consentement">
    <p>Lors de sa première visite, l’utilisateur peut accepter ou refuser les cookies non essentiels à partir du bandeau de consentement. Aucun traceur publicitaire ou autre traceur soumis à consentement ne doit être activé avant l’obtention de cet accord.</p>
    <p>L’utilisateur peut modifier ses préférences ou retirer son consentement à tout moment depuis le lien « Gérer mes cookies » accessible sur le site.</p>
    <button type="button" onClick={() => window.dispatchEvent(new Event('noema-open-cookie-preferences'))} className="font-bold text-[#d15a3a] underline">Gérer mes cookies</button>
  </Section>
  <Section title="Durée de conservation">
    <p>Les durées de vie des cookies varient selon leur fonction et leur fournisseur. Le choix de consentement enregistré sur ce site est conservé pendant six mois. Les informations relatives aux catégories de traceurs et au consentement sont détaillées dans la présente politique.</p>
  </Section>
  <Section title="Services tiers">
    <p>Certains services tiers, notamment Google et Meta, peuvent déposer des cookies lorsque leurs fonctionnalités sont activées avec le consentement requis. Les informations complémentaires concernant le traitement des données personnelles sont disponibles dans notre <a className="underline" href="/politique-de-confidentialite/">Politique de confidentialité</a>.</p>
  </Section>
  <Section title="Contact">
    <p>Pour toute question relative aux cookies : URIEL GROUP SAS, {companyAddress}.</p>
    <p>Email : {contact}.</p>
  </Section>
</>;
