import data from './products.json';

export type Product = (typeof data.products)[number];
export type Category = (typeof data.categories)[number];

export const products = data.products;
export const categories = data.categories;
export const companyImages = data.companyImages;

export const company = {
  name: 'HealthCare Direct',
  legalName: 'HealthCare Direct (K) Ltd',
  founded: 1996,
  positioning:
    'Direct importers and distributors of medical disposables, first aid kits, personal protective equipment and rubber bands.',
  vision: 'To be the regional leaders of provision of Personal Protective Equipment and Medical Disposables.',
  address: ['Unit 23/24, Alpha Centre', 'Mombasa Road', 'P.O. Box 46414-00100 GPO', 'Nairobi, Kenya'],
  addressLine: 'Unit 23/24, Alpha Centre, Mombasa Road, Nairobi',
  mapsUrl: 'https://www.google.com/maps/search/?api=1&query=Alpha+Centre+Mombasa+Road+Nairobi',
  hours: [
    { days: 'Monday to Friday', time: '8:00 am – 4:45 pm' },
    { days: 'Saturday', time: '8:00 am – 12:30 pm' },
    { days: 'Sunday and public holidays', time: 'Closed' },
  ],
  social: {
    facebook: 'https://www.facebook.com/healthcaredirectke/',
    linkedin: 'https://www.linkedin.com/company/healthcare-direct-kenya/',
  },
};

// Approved by Ashni on 14 Dec 2026. Do not add reception@ or 0703 238 548.
export const contacts = {
  emails: [
    { label: 'Sales and bulk orders', value: 'sales@hcdke.com', primary: true },
    { label: 'General enquiries', value: 'enquiries@hcdke.com' },
  ],
  phones: [
    { label: 'Sales (call or WhatsApp)', value: '+254 722 513 637', tel: '+254722513637', whatsapp: true, primary: true },
    { label: 'Sales, second line', value: '+254 733 570 419', tel: '+254733570419' },
    { label: 'Office landline', value: '+254 20 356 6670', tel: '+254203566670' },
  ],
};

export const primaryEmail = contacts.emails[0];
export const primaryPhone = contacts.phones[0];

export const industries = [
  { name: 'Hospitals and clinics', icon: 'hospital', text: 'Examination and surgical gloves, masks, caps, aprons, bandages and gauze.' },
  { name: 'Dental and laboratories', icon: 'flask', text: 'Powder-free latex and nitrile gloves, masks and eye protection.' },
  { name: 'Flower farms and horticulture', icon: 'flower', text: 'Rubber bands for flower packing, work gloves and cold room gloves.' },
  { name: 'Food processing', icon: 'food', text: 'Hair nets, aprons, shoe covers, polythene and nitrile gloves.' },
  { name: 'Construction and industry', icon: 'hardhat', text: 'Work and leather gloves, respirators, goggles, ear protection and hi-vis.' },
  { name: 'Transport and PSVs', icon: 'bus', text: 'Wall-mountable PSV first aid kits and compact kits for vehicles.' },
  { name: 'Schools and offices', icon: 'building', text: 'Occupational first aid kits, thermometers and hygiene supplies.' },
  { name: 'Retail and wholesale', icon: 'store', text: 'Branded HealthCare and HandCare stock, supplied in bulk.' },
];
