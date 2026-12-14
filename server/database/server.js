const express = require('express');
const cors = require('cors');
const mongoose = require('mongoose');

const app = express();
app.use(cors());
app.use(express.json());

const dealers = [
  { id: 1, full_name: "Best Cars of Kansas City", city: "Kansas City", state: "Kansas", address: "1250 Market Street", phone: "(800) 555-0101" },
  { id: 2, full_name: "Best Cars of Wichita", city: "Wichita", state: "Kansas", address: "2400 East Central", phone: "(800) 555-0102" },
  { id: 3, full_name: "Best Cars of Dallas", city: "Dallas", state: "Texas", address: "800 Main Street", phone: "(800) 555-0103" },
  { id: 4, full_name: "Best Cars of Denver", city: "Denver", state: "Colorado", address: "90 Broadway", phone: "(800) 555-0104" }
];

let reviews = [
  { id: 1, dealer_id: 1, name: "Jordan Lee", review: "Fantastic services and friendly staff.", sentiment: "positive" },
  { id: 2, dealer_id: 1, name: "Morgan Reed", review: "Great selection and a smooth experience.", sentiment: "positive" },
  { id: 3, dealer_id: 3, name: "Taylor Smith", review: "The process was slow but the team was helpful.", sentiment: "neutral" }
];

const ReviewSchema = new mongoose.Schema({
  id: Number, dealer_id: Number, name: String, review: String, sentiment: String,
  createdAt: { type: Date, default: Date.now }
});
let Review;

app.get('/health', (_req, res) => res.json({ status: 'ok', service: 'dealer-review-api' }));
app.get('/fetchDealers', (_req, res) => res.json(dealers));
app.get('/fetchDealers/:state', (req, res) =>
  res.json(dealers.filter(d => d.state.toLowerCase() === req.params.state.toLowerCase())));
app.get('/fetchDealer/:id', (req, res) => {
  const dealer = dealers.find(item => item.id === Number(req.params.id));
  return dealer ? res.json(dealer) : res.status(404).json({ error: 'Dealer not found' });
});
app.get('/fetchReviews', async (_req, res, next) => {
  try { return res.json(Review ? await Review.find().sort({ createdAt: -1 }).lean() : reviews); }
  catch (error) { return next(error); }
});
app.get('/fetchReviews/dealer/:id', async (req, res, next) => {
  try {
    const result = Review
      ? await Review.find({ dealer_id: Number(req.params.id) }).sort({ createdAt: -1 }).lean()
      : reviews.filter(item => item.dealer_id === Number(req.params.id)).sort((a, b) => b.id - a.id);
    return res.json(result);
  } catch (error) { return next(error); }
});
app.get('/fetchReview/dealer/:id', async (req, res, next) => {
  try {
    const result = Review
      ? await Review.find({ dealer_id: Number(req.params.id) }).sort({ createdAt: -1 }).lean()
      : reviews.filter(item => item.dealer_id === Number(req.params.id));
    return res.json(result);
  } catch (error) { return next(error); }
});
app.post('/insertReview', async (req, res, next) => {
  try {
    const { dealer_id, name, review } = req.body;
    if (!dealer_id || !String(review || '').trim()) {
      return res.status(400).json({ error: 'dealer_id and review are required' });
    }
    const item = {
      id: Date.now(), dealer_id: Number(dealer_id), name: name || 'Customer',
      review: String(review).trim(), sentiment: 'pending'
    };
    if (Review) {
      const created = await Review.create(item);
      return res.status(201).json(created);
    }
    reviews.unshift(item);
    return res.status(201).json(item);
  } catch (error) { return next(error); }
});

const port = process.env.PORT || 5001;
async function start() {
  if (process.env.MONGODB_URI) {
    try {
      await mongoose.connect(process.env.MONGODB_URI);
      Review = mongoose.models.Review || mongoose.model('Review', ReviewSchema);
      console.log('MongoDB connected');
    } catch (error) {
      console.error('MongoDB connection failed:', error.message);
    }
  }
  app.listen(port, () => console.log(`Dealer API listening on ${port}`));
}
if (require.main === module) start();
module.exports = { app };
