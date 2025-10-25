"""
Competitor data models
Represents competitor information gathered during research
"""
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from datetime import datetime


@dataclass
class PricingPlan:
    """Represents a pricing plan/tier"""
    name: str  # e.g., "Basic", "Pro", "Enterprise"
    price: float
    currency: str  # e.g., "EUR", "USD", "JPY"
    period: str  # e.g., "month", "year", "one-time"
    features: List[str] = field(default_factory=list)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "price": self.price,
            "currency": self.currency,
            "period": self.period,
            "features": self.features
        }


@dataclass
class CompanyContact:
    """Contact information for a company"""
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    website: Optional[str] = None
    social_media: Dict[str, str] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "email": self.email,
            "phone": self.phone,
            "address": self.address,
            "website": self.website,
            "social_media": self.social_media
        }


@dataclass
class Competitor:
    """
    Represents a competitor company
    Data gathered from web scraping and translation
    """
    id: str
    name: str
    country: str
    market: str
    website: str
    
    # Company info
    description: str = ""
    industry: str = ""
    founded_year: Optional[int] = None
    company_size: Optional[str] = None  # e.g., "10-50", "50-200"
    
    # Product/Service info
    product_name: Optional[str] = None
    product_category: Optional[str] = None
    features: List[str] = field(default_factory=list)
    unique_selling_points: List[str] = field(default_factory=list)
    
    # Pricing
    pricing_plans: List[PricingPlan] = field(default_factory=list)
    pricing_model: Optional[str] = None  # e.g., "subscription", "one-time", "freemium"
    free_trial: Optional[bool] = None
    
    # Contact
    contact: Optional[CompanyContact] = None
    
    # Market presence
    target_markets: List[str] = field(default_factory=list)
    languages_supported: List[str] = field(default_factory=list)
    
    # Metadata
    source_urls: List[str] = field(default_factory=list)
    scraped_at: Optional[datetime] = None
    translated_from: Optional[str] = None  # Language code if translated
    
    # Additional data
    extra_data: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        if self.scraped_at is None:
            self.scraped_at = datetime.now()
        if self.contact is None:
            self.contact = CompanyContact(website=self.website)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for storage/export"""
        return {
            "id": self.id,
            "name": self.name,
            "country": self.country,
            "market": self.market,
            "website": self.website,
            "description": self.description,
            "industry": self.industry,
            "founded_year": self.founded_year,
            "company_size": self.company_size,
            "product_name": self.product_name,
            "product_category": self.product_category,
            "features": self.features,
            "unique_selling_points": self.unique_selling_points,
            "pricing_plans": [p.to_dict() for p in self.pricing_plans],
            "pricing_model": self.pricing_model,
            "free_trial": self.free_trial,
            "contact": self.contact.to_dict() if self.contact else None,
            "target_markets": self.target_markets,
            "languages_supported": self.languages_supported,
            "source_urls": self.source_urls,
            "scraped_at": self.scraped_at.isoformat() if self.scraped_at else None,
            "translated_from": self.translated_from,
            "extra_data": self.extra_data
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Competitor":
        """Create Competitor from dictionary"""
        # Convert pricing plans
        if "pricing_plans" in data:
            data["pricing_plans"] = [
                PricingPlan(**plan) if isinstance(plan, dict) else plan
                for plan in data["pricing_plans"]
            ]
        
        # Convert contact
        if "contact" in data and isinstance(data["contact"], dict):
            data["contact"] = CompanyContact(**data["contact"])
        
        # Convert scraped_at
        if "scraped_at" in data and isinstance(data["scraped_at"], str):
            data["scraped_at"] = datetime.fromisoformat(data["scraped_at"])
        
        return cls(**data)
    
    def get_price_range(self) -> Dict[str, Any]:
        """Get price range across all plans"""
        if not self.pricing_plans:
            return {"min": None, "max": None, "currency": None}
        
        prices = [plan.price for plan in self.pricing_plans]
        currency = self.pricing_plans[0].currency if self.pricing_plans else None
        
        return {
            "min": min(prices),
            "max": max(prices),
            "currency": currency
        }
    
    def has_pricing_info(self) -> bool:
        """Check if pricing information is available"""
        return len(self.pricing_plans) > 0


@dataclass
class CompetitorList:
    """Collection of competitors for a research task"""
    market: str
    product: str
    competitors: List[Competitor] = field(default_factory=list)
    total_found: int = 0
    search_timestamp: Optional[datetime] = None
    
    def __post_init__(self):
        if self.search_timestamp is None:
            self.search_timestamp = datetime.now()
        self.total_found = len(self.competitors)
    
    def add_competitor(self, competitor: Competitor):
        """Add a competitor to the list"""
        self.competitors.append(competitor)
        self.total_found = len(self.competitors)
    
    def get_by_name(self, name: str) -> Optional[Competitor]:
        """Find competitor by name"""
        for comp in self.competitors:
            if comp.name.lower() == name.lower():
                return comp
        return None
    
    def get_competitors_with_pricing(self) -> List[Competitor]:
        """Get only competitors that have pricing info"""
        return [c for c in self.competitors if c.has_pricing_info()]
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        return {
            "market": self.market,
            "product": self.product,
            "competitors": [c.to_dict() for c in self.competitors],
            "total_found": self.total_found,
            "search_timestamp": self.search_timestamp.isoformat() if self.search_timestamp else None
        }
