"""
Report data models
Represents the final research report and analysis
"""
from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from datetime import datetime
from .competitor import Competitor, CompetitorList


@dataclass
class PricingAnalysis:
    """Analysis of pricing across competitors"""
    currency: str
    min_price: float
    max_price: float
    avg_price: float
    median_price: float
    pricing_models: Dict[str, int]  # model type -> count
    free_trial_count: int
    total_analyzed: int
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "currency": self.currency,
            "min_price": self.min_price,
            "max_price": self.max_price,
            "avg_price": self.avg_price,
            "median_price": self.median_price,
            "pricing_models": self.pricing_models,
            "free_trial_count": self.free_trial_count,
            "total_analyzed": self.total_analyzed
        }


@dataclass
class FeatureAnalysis:
    """Analysis of features across competitors"""
    common_features: List[Dict[str, Any]]  # feature -> percentage of competitors offering it
    unique_features: Dict[str, List[str]]  # competitor -> unique features
    feature_categories: Dict[str, List[str]]  # category -> features
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "common_features": self.common_features,
            "unique_features": self.unique_features,
            "feature_categories": self.feature_categories
        }


@dataclass
class MarketInsight:
    """A single market insight or finding"""
    title: str
    description: str
    category: str  # e.g., "pricing", "features", "market-trend"
    importance: str = "medium"  # low, medium, high
    supporting_data: Dict[str, Any] = field(default_factory=dict)
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "importance": self.importance,
            "supporting_data": self.supporting_data
        }


@dataclass
class Report:
    """
    Final research report
    Synthesized from all gathered data
    """
    id: str
    title: str
    
    # Research parameters
    product: str
    markets: List[str]
    
    # Executive summary
    summary: str = ""
    key_findings: List[str] = field(default_factory=list)
    
    # Competitor data
    competitors_by_market: Dict[str, CompetitorList] = field(default_factory=dict)
    total_competitors: int = 0
    
    # Analysis
    pricing_analysis: Optional[PricingAnalysis] = None
    feature_analysis: Optional[FeatureAnalysis] = None
    market_insights: List[MarketInsight] = field(default_factory=list)
    
    # Recommendations
    recommendations: List[str] = field(default_factory=list)
    opportunities: List[str] = field(default_factory=list)
    threats: List[str] = field(default_factory=list)
    
    # Metadata
    generated_at: Optional[datetime] = None
    generated_by: str = "AI Market Research Agent"
    research_duration: Optional[int] = None  # in seconds
    
    # Sources
    data_sources: List[str] = field(default_factory=list)
    languages_translated: List[str] = field(default_factory=list)
    
    def __post_init__(self):
        if self.generated_at is None:
            self.generated_at = datetime.now()
        self._calculate_totals()
    
    def _calculate_totals(self):
        """Calculate total competitors across all markets"""
        self.total_competitors = sum(
            cl.total_found for cl in self.competitors_by_market.values()
        )
    
    def add_market_data(self, market: str, competitor_list: CompetitorList):
        """Add competitor data for a market"""
        self.competitors_by_market[market] = competitor_list
        self._calculate_totals()
    
    def add_insight(self, insight: MarketInsight):
        """Add a market insight"""
        self.market_insights.append(insight)
    
    def add_recommendation(self, recommendation: str):
        """Add a recommendation"""
        self.recommendations.append(recommendation)
    
    def get_all_competitors(self) -> List[Competitor]:
        """Get all competitors across all markets"""
        all_comps = []
        for comp_list in self.competitors_by_market.values():
            all_comps.extend(comp_list.competitors)
        return all_comps
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for export"""
        return {
            "id": self.id,
            "title": self.title,
            "product": self.product,
            "markets": self.markets,
            "summary": self.summary,
            "key_findings": self.key_findings,
            "competitors_by_market": {
                market: comp_list.to_dict()
                for market, comp_list in self.competitors_by_market.items()
            },
            "total_competitors": self.total_competitors,
            "pricing_analysis": self.pricing_analysis.to_dict() if self.pricing_analysis else None,
            "feature_analysis": self.feature_analysis.to_dict() if self.feature_analysis else None,
            "market_insights": [i.to_dict() for i in self.market_insights],
            "recommendations": self.recommendations,
            "opportunities": self.opportunities,
            "threats": self.threats,
            "generated_at": self.generated_at.isoformat() if self.generated_at else None,
            "generated_by": self.generated_by,
            "research_duration": self.research_duration,
            "data_sources": self.data_sources,
            "languages_translated": self.languages_translated
        }
    
    def to_markdown(self) -> str:
        """Generate a markdown-formatted report"""
        md = []
        
        # Header
        md.append(f"# {self.title}\n")
        md.append(f"**Product:** {self.product}\n")
        md.append(f"**Markets:** {', '.join(self.markets)}\n")
        md.append(f"**Generated:** {self.generated_at.strftime('%Y-%m-%d %H:%M:%S')}\n")
        md.append(f"**Total Competitors Found:** {self.total_competitors}\n")
        md.append("\n---\n")
        
        # Executive Summary
        md.append("## Executive Summary\n")
        md.append(f"{self.summary}\n")
        md.append("\n")
        
        # Key Findings
        if self.key_findings:
            md.append("### Key Findings\n")
            for finding in self.key_findings:
                md.append(f"- {finding}\n")
            md.append("\n")
        
        # Market Overview
        md.append("## Market Overview\n")
        for market, comp_list in self.competitors_by_market.items():
            md.append(f"### {market.title()}\n")
            md.append(f"**Competitors Found:** {comp_list.total_found}\n\n")
            
            for comp in comp_list.competitors:
                md.append(f"#### {comp.name}\n")
                md.append(f"- **Website:** {comp.website}\n")
                if comp.description:
                    md.append(f"- **Description:** {comp.description}\n")
                if comp.pricing_plans:
                    md.append(f"- **Pricing:** {len(comp.pricing_plans)} plans available\n")
                if comp.features:
                    md.append(f"- **Key Features:** {', '.join(comp.features[:5])}\n")
                md.append("\n")
        
        # Pricing Analysis
        if self.pricing_analysis:
            md.append("## Pricing Analysis\n")
            pa = self.pricing_analysis
            md.append(f"- **Price Range:** {pa.currency} {pa.min_price} - {pa.max_price}\n")
            md.append(f"- **Average Price:** {pa.currency} {pa.avg_price:.2f}\n")
            md.append(f"- **Median Price:** {pa.currency} {pa.median_price:.2f}\n")
            md.append(f"- **Free Trials:** {pa.free_trial_count}/{pa.total_analyzed} competitors\n")
            md.append("\n")
        
        # Market Insights
        if self.market_insights:
            md.append("## Key Insights\n")
            for insight in self.market_insights:
                md.append(f"### {insight.title}\n")
                md.append(f"{insight.description}\n\n")
        
        # Recommendations
        if self.recommendations:
            md.append("## Recommendations\n")
            for rec in self.recommendations:
                md.append(f"- {rec}\n")
            md.append("\n")
        
        # Opportunities & Threats
        if self.opportunities:
            md.append("### Opportunities\n")
            for opp in self.opportunities:
                md.append(f"- {opp}\n")
            md.append("\n")
        
        if self.threats:
            md.append("### Threats\n")
            for threat in self.threats:
                md.append(f"- {threat}\n")
            md.append("\n")
        
        return "".join(md)
