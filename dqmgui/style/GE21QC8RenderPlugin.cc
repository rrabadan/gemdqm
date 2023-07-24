#include "DQM/DQMRenderPlugin.h"
 
#include "TH1F.h"
#include "TH2F.h"
#include "TCanvas.h"
#include "TPaveStats.h"
#include "TPRegexp.h"
#include "TStyle.h"

#include <cassert>

//----------------------------------------------------------------------------------------------------

class GE21QC8RenderPlugin : public DQMRenderPlugin
{

public:
  int nInitColorStatus;
  
  GE21QC8RenderPlugin() : DQMRenderPlugin() {
    nInitColorStatus = -1;
  };
  
  virtual bool applies(const VisDQMObject &o, const VisDQMImgInfo &) override
  {
    if ((o.name.find( "GE21QC8/" ) != std::string::npos))
      return true;
    return false;
  }

  virtual void preDraw(TCanvas *c, const VisDQMObject &o, const VisDQMImgInfo &, VisDQMRenderInfo &) override
  {
    if (o.object == nullptr)
      return;

    c->cd();

    gStyle->SetOptStat(10);

    if (dynamic_cast<TH1F*>(o.object))
    {
      preDrawTH1F(c, o);
    }
    else if (dynamic_cast<TH2F*>(o.object))
    {
      preDrawTH2F(c, o);
    }
  }

  virtual void postDraw( TCanvas *c, const VisDQMObject &o, const VisDQMImgInfo &) override
  {
    if (o.object == nullptr)
      return;

    c->cd();

    gStyle->SetOptStat(10);

    if (dynamic_cast<TH1F*>(o.object))
    {
      postDrawTH1F(c, o);
    }
    else if (dynamic_cast<TH2F*>(o.object))
    {
      postDrawTH2F(c, o);
    }
  }

private:
  const int kEntriesColor_ = kAzure - 5;
  const int kEfficiencyColor_ = 46;

  void preDrawTH1F(TCanvas *, const VisDQMObject &o)
  {
    if (o.object == nullptr)
      return;

    bool setColor = true;

    TH1F* obj = dynamic_cast<TH1F*>(o.object);
    assert(obj);

    if (setColor)
      obj->SetLineColor(2);

    obj->SetLineWidth(2);
  }

  void preDrawTH2F(TCanvas *, const VisDQMObject &o)
  {
    TH2F* obj = dynamic_cast<TH2F*>(o.object);
    assert(obj);

    obj->SetOption("colz");

    if ((o.name.find( "GE21QC8/DAQStatus/AMCStatus/EventBased/" ) != std::string::npos)) {
      drawEventBased(obj);
    }

    gPad->SetGridx();
    gPad->SetGridy();
  }

  void postDrawTH1F(TCanvas *c, const VisDQMObject &o)
  {
    TH1F* obj = dynamic_cast<TH1F*>(o.object);
    assert(obj);

    c->SetGridx();
    c->SetGridy();
  }

  void postDrawTH2F(TCanvas *c, const VisDQMObject &o)
  {
    TH2F* obj = dynamic_cast<TH2F*>(o.object);
    assert(obj);
      
    c->SetGridx();
    c->SetGridy();
  }
  
  void drawEventBased(TH2F *h2Curr)
  {
    int nNbinsX = h2Curr->GetNbinsX();
    int nNbinsXActual = 0;
    
    for (int i = 1; i <= nNbinsX; i++) {
      nNbinsXActual = i;
      if (h2Curr->GetBinContent(nNbinsXActual, 0) <= 0)
        break;
    }
    h2Curr->GetXaxis()->SetRange(1, nNbinsXActual);
  }

};

//----------------------------------------------------------------------------------------------------
static GE21QC8RenderPlugin instance;
