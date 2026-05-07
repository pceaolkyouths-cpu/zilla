// src/pages/SearchPage.jsx
import { useSearchParams } from 'react-router-dom';
import StorePage from './StorePage';

// SearchPage just renders StorePage which already handles ?q= param
export default function SearchPage() {
  return <StorePage />;
}